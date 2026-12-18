"""Background montages for the portfolio: fragments of each project's clips, max ~60 s, 960x540, no audio."""
import subprocess, json, sys, os
os.chdir(os.path.join(os.path.dirname(__file__), '..', 'portfolio'))
GROUPS = {
 'coche-rc': ['rc-pruebas','rc-giro'],
 'admision': ['admision-cad'],
 'estribo': ['estribo-montado','estribo-moto','estribo-comparacion'],
 'motor-ktm': ['motor-culata','motor-eje','motor-embrague','motor-pieza'],
 'cam': ['cam-croquis','cam-modelo','cam-utillaje','cam-plano'],
 'rodadas': ['rodada-muro','rodada-box','rodada-arranque','rodada-pista'],
 'escape': ['escape-moto'],
 'fotoelasticidad': ['fotoelasticidad','fotoelasticidad-ensayo'],
 'gopro': ['gopro-plano'],
 'kart': ['kart-vista','kart-freno-1','kart-freno-2','kart-bomba','kart-medida'],
}
def dur(f):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
only = sys.argv[1:]
for key, clips in GROUPS.items():
    if only and key not in only: continue
    files = [f'video/{c}.mp4' for c in clips]
    per = min(12, max(3, 60/len(files)))
    args, parts = [], []
    for k,f in enumerate(files):
        d = dur(f); seg = min(per, d-0.1); st = max(0, min(d*0.1, d-seg-0.05))
        args += ['-ss', f'{st:.2f}', '-t', f'{seg:.2f}', '-i', f]
        parts.append(f'[{k}:v]scale=960:540:force_original_aspect_ratio=increase,crop=960:540,fps=24,setsar=1[v{k}]')
    fc = ';'.join(parts) + ';' + ''.join(f'[v{k}]' for k in range(len(files))) + f'concat=n={len(files)}:v=1:a=0[out]'
    out = f'video/bg-{key}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',fc,'-map','[out]','-c:v','libx264','-preset','veryfast','-crf','33','-pix_fmt','yuv420p','-movflags','+faststart',out], check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss','1','-i',out,'-frames:v','1','-vf','scale=480:-2','-q:v','6',out.replace('.mp4','.jpg')], check=True)
    print(key, round(dur(out),1), 's', os.path.getsize(out)//1024, 'KB')
