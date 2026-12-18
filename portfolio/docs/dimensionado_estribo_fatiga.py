import math
from scipy.optimize import fsolve

# ==============================================================================
#  1. MATERIAL: ALUMINIO 6082-T6
# ==============================================================================
CONFIG_MATERIAL = {
    "nombre": "Aluminio 6082-T6 (Estándar UPM)",
    "S_y":  260.0,  # Fluencia
    "S_ut": 310.0,  # Rotura
    "S_e_prime": 95.0, # Límite base
    "E": 70000.0,
    "Densidad": 2.70e-6
}

# ==============================================================================
#  2. FACTORES FATIGA
# ==============================================================================
CONFIG_FATIGA = {
    "ka_superficie": 0.85, 
    "kb_tamano": "AUTO", 
    "kc_tipo_carga": 1.0, 
    "kd_temperatura": 1.0, 
    "ke_fiabilidad": 0.814, 
    "k_extra_seguridad": 0.9,
    "Kf_concentrador": 1.7 
}

# ==============================================================================
#  3. CÁLCULO
# ==============================================================================

def calcular_kb(diametro):
    val_manual = CONFIG_FATIGA["kb_tamano"]
    if isinstance(val_manual, (int, float)): return val_manual
    d = diametro
    if d <= 2.79: return 1.0
    elif d <= 51: return 1.24 * (d ** -0.107)
    elif d <= 254: return 1.51 * (d ** -0.157)
    else: return 0.6

def calcular_resistencia_fatiga_real(diametro):
    S_prime = CONFIG_MATERIAL["S_e_prime"]
    ka = CONFIG_FATIGA["ka_superficie"]
    kb = calcular_kb(diametro)
    k_otros = CONFIG_FATIGA["kc_tipo_carga"] * CONFIG_FATIGA["kd_temperatura"] * \
              CONFIG_FATIGA["ke_fiabilidad"] * CONFIG_FATIGA["k_extra_seguridad"]
    return S_prime * ka * kb * k_otros, kb

def calcular_tensiones(fuerza_max, d_ext, espesor, longitud):
    d_int = d_ext - 2 * espesor
    if d_int <= 0.5: return None 
    W = (math.pi * (d_ext**4 - d_int**4)) / (32 * d_ext)
    
    # Ciclo de carga
    F_max = fuerza_max
    F_min = -fuerza_max / 5.0
    M_max = F_max * longitud
    M_min = F_min * longitud
    
    # Tensiones Nominales
    sig_max_nom = M_max / W
    sig_min_nom = M_min / W
    sig_m_nom = (sig_max_nom + sig_min_nom) / 2
    sig_a_nom = (sig_max_nom - sig_min_nom) / 2
    
    # Concentrador Kf
    Kf = CONFIG_FATIGA["Kf_concentrador"]
    sigma_m = sig_m_nom * Kf
    sigma_a = sig_a_nom * Kf
    sigma_max_abs = abs(sig_max_nom) * Kf
    
    # --- CÁLCULO CLAVE: Tensión Reversible Equivalente (Goodman) ---
    Sut = CONFIG_MATERIAL["S_ut"]
    # Esta es la tensión que usaremos para entrar en la curva S-N (a, b)
    sigma_rev = sigma_a / (1 - (sigma_m / Sut))
    
    return sigma_m, sigma_a, sigma_max_abs, sigma_rev, W

def calcular_vida_estimada(sigma_rev, Se_real):
    """Calcula N (ciclos) y hace la comprobación inversa."""
    Sut = CONFIG_MATERIAL["S_ut"]
    
    # 1. Definir Límites
    if sigma_rev <= Se_real:
        return "> 500 Millones (Infinita)", None
    if sigma_rev >= 0.9 * Sut:
        return "< 1.000 (Vida muy corta)", None
        
    # 2. Calcular constantes a y b (Curva S-N)
    f = 0.9
    S_1000 = f * Sut
    N_e = 5e8 # 500 millones (Aluminio)
    
    # Pendiente b y constante a
    b = math.log10(S_1000 / Se_real) / math.log10(1000 / N_e)
    a = S_1000 / (1000 ** b)
    
    # 3. Calcular N (Camino de IDA)
    try:
        N = (sigma_rev / a) ** (1/b)
        texto_vida = f"{int(N):,d} ciclos"
        
        # 4. COMPROBACIÓN INVERSA (Camino de VUELTA)
        # Usamos N para calcular qué tensión debería haber
        S_calculada = a * (N ** b)
        
        return texto_vida, S_calculada
        
    except:
        return "Error Matemático", None

def obtener_fos(fuerza, d_ext, espesor, longitud):
    res = calcular_tensiones(fuerza, d_ext, espesor, longitud)
    if res is None: return 0,0,0,0,0
    
    sig_m, sig_a, sig_max, sig_rev, _ = res
    Se_real, _ = calcular_resistencia_fatiga_real(d_ext)
    Sy = CONFIG_MATERIAL["S_y"]
    Sut = CONFIG_MATERIAL["S_ut"]
    
    fos_langer = Sy / sig_max if sig_max > 0 else 999
    
    # Goodman
    term_goodman = (sig_a / Se_real) + (sig_m / Sut)
    fos_goodman = 1.0 / term_goodman if term_goodman > 0 else 999
    
    # ASME
    term_asme = math.sqrt((sig_a / Se_real)**2 + (sig_m / Sy)**2)
    fos_asme = 1.0 / term_asme if term_asme > 0 else 999
    
    return fos_langer, fos_goodman, fos_asme, Se_real, sig_rev

def error_solver_fatiga(d_prueba, espesor, fuerza, longitud, fos_objetivo):
    d_val = float(d_prueba[0])
    if d_val <= (espesor * 2 + 0.5): return 100.0 
    _, fos_good, _, _, _ = obtener_fos(fuerza, d_val, espesor, longitud)
    return fos_good - fos_objetivo

def mostrar_informe(titulo, fuerza, d_ext, espesor, longitud):
    fos_lang, fos_good, fos_asme, Se_real, sig_rev = obtener_fos(fuerza, d_ext, espesor, longitud)
    d_int = d_ext - 2 * espesor
    peso = (math.pi/4)*(d_ext**2 - d_int**2) * longitud * CONFIG_MATERIAL["Densidad"] * 1000 
    
    # Obtenemos vida y la comprobación
    vida_estimada, check_tension = calcular_vida_estimada(sig_rev, Se_real)
    
    print(f"\n{'='*65}")
    print(f"   INFORME: {titulo}")
    print(f"{'='*65}")
    print(" >>> GEOMETRÍA (6082-T6):")
    print(f"  - D.Exterior: {d_ext:.4f} mm")
    print(f"  - Espesor:    {espesor:.2f} mm")
    print(f"  - D.Interior: {d_int:.4f} mm")
    print(f"  - PESO:       {peso:.2f} g")
    print("-" * 65)
    print(" >>> CÁLCULO DE RESISTENCIA:")
    print(f"  - Tensión Goodman (Rev): {sig_rev:.2f} MPa")
    print(f"  - Límite Fatiga Real:    {Se_real:.2f} MPa")
    
    if check_tension:
        print(f"  - (Check Inverso: Sf para {vida_estimada} = {check_tension:.2f} MPa)")
        if abs(check_tension - sig_rev) < 0.1:
            print("    [OK] El cálculo de ciclos coincide con la tensión aplicada.")
    
    print("-" * 65)
    print(f"  1. GOODMAN (Fatiga):   FoS = {fos_good:.4f}")
    print(f"  2. LANGER (Estática):  FoS = {fos_lang:.4f}")
    print("-" * 65)
    print(f"  >>> VIDA ESTIMADA: {vida_estimada}")
    print(f"{'='*65}\n")

# ==============================================================================
#  MAIN
# ==============================================================================
if __name__ == "__main__":
    print("\n--- OPTIMIZADOR FATIGA MOTOSTUDENT (ALUMINIO 6082-T6) ---")
    try:
        f_input = float(input("1. Fuerza (N): "))
        l_input = float(input("2. Longitud (mm): "))
        d_inicial = float(input("3. Diámetro Ext (mm): "))
        t_input = float(input("4. Espesor (mm): "))
        
        mostrar_informe("DISEÑO ACTUAL", f_input, d_inicial, t_input, l_input)
        
        if input("¿Optimizar? (s/n): ").lower() == 's':
            fos_target = float(input(">> FoS Fatiga Objetivo: "))
            solucion = fsolve(error_solver_fatiga, x0=[d_inicial], args=(t_input, f_input, l_input, fos_target))
            mostrar_informe(f"OPTIMIZADO (FoS {fos_target})", f_input, float(solucion[0]), t_input, l_input)
            
    except ValueError: print("Error de números.")
    except Exception as e: print(f"Error: {e}")