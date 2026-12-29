"""Extração e diagramação locais. A interpretação cabe à conversa atual."""
import sys, json, re, tempfile, os
from pathlib import Path
from urllib.parse import urlparse,parse_qs
# Use as bibliotecas privadas do usuário, inclusive quando o Codex copiar a skill.
if sys.platform=='win32':
    sys.path.insert(0,str(Path(os.environ['LOCALAPPDATA'])/'Video2PDF/py312-v1'))
    node=Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin'
    if (node/'node.exe').exists():
        os.environ['PATH']=str(node)+os.pathsep+os.environ.get('PATH','')

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

def youtube(s):
    # Reconstrói o link a partir do ID, descartando playlist e rastreadores.
    u=urlparse(s if '://' in s else 'https://'+s)
    host=u.hostname or ''
    if host=='youtu.be':
        key=u.path[1:]
    elif host in ('youtube.com','www.youtube.com','m.youtube.com','music.youtube.com'):
        key=parse_qs(u.query).get('v',[''])[0] if u.path=='/watch' else re.sub('^/(shorts|embed|live)/','',u.path)
    else:
        key=''
    if not re.fullmatch('[A-Za-z0-9_-]{11}',key):
        raise ValueError('Cole o link de um vídeo do YouTube ou escolha um arquivo existente.')
    return 'https://www.youtube.com/watch?v='+key

def download(url,d,log):
    from yt_dlp import YoutubeDL
    opts=dict(max_filesize=800_000_000,quiet=True,noprogress=True,noplaylist=True,no_warnings=True,js_runtimes={'node':{}},
              outtmpl=str(d/'%(format_id)s.%(ext)s'),socket_timeout=25,retries=2,
              format='bestvideo[height<=720][ext=mp4]/best[height<=720]')
    with YoutubeDL(opts) as y:
        info=y.extract_info(url,download=False)
        if not info.get('duration') or info['duration']>3600: raise ValueError('Envie um trecho de até uma hora.')
        if info.get('is_live'): raise ValueError('Aguarde o fim da transmissão.')
        video=Path(y.prepare_filename(info))
        y.process_info(info)
        if not video.is_file(): raise ValueError("Vídeo indisponível ou acima de 800 MB.")
        # Prefira legendas humanas antes das automáticas.
        subs=[]
        for field in ('subtitles','automatic_captions'):
            langs=info.get(field) or {}
            order=sorted(langs,key=lambda k:(not k.endswith('-orig'),not k.startswith('pt'),not k.startswith('en')))
            for lang in order:
                if field=='automatic_captions' and not (lang.endswith('-orig') or lang==info.get('language')): continue
                link=next((f['url'] for f in langs[lang] if f['ext']=='json3'),None)
                if not link: continue
                try:
                    with y.urlopen(link) as resp:
                        events=json.load(resp)['events']
                    subs=[(e['tStartMs']/1000,''.join(a.get('utf8','') for a in e['segs']).strip()) for e in events if e.get('segs')]
                    subs=[x for x in subs if x[1]]
                except Exception:
                    continue
                if subs: break
            if subs: break
        if not subs and info.get('acodec')=='none':
            log('Obtendo a faixa de áudio…')
            with YoutubeDL(dict(opts,format='bestaudio')) as a:
                audio=a.extract_info(url)
                return video,info['title'],subs,Path(a.prepare_filename(audio))
        return video,info['title'],subs,video

def srt(path):
    if not path.exists(): return []
    out=[]
    for block in re.split(r'\n\s*\n',path.read_text(encoding='utf-8-sig')):
        m=re.search(r'(\d+):(\d+):(\d+)[,.](\d+) --> .*\n([\s\S]+)',block)
        if m:
            h,mi,s,ms,line=m.groups()
            out.append((3600*int(h)+60*int(mi)+int(s)+float('0.'+ms),re.sub('<[^>]+>','',line).strip()))
    return out

def speech(path,log):
    import av
    with av.open(str(path)) as c:
        if not c.streams.audio: return []
    log('Transcrevendo no computador. O primeiro uso baixa o modelo Whisper base…')
    from faster_whisper import WhisperModel
    os.environ.setdefault('HF_HUB_DISABLE_XET','1')
    model=WhisperModel('base',device='cpu',compute_type='int8')
    segments,_=model.transcribe(str(path),beam_size=3,vad_filter=True)
    return [(s.start,s.text.strip()) for s in segments]

def stamp(t):
    return f'{int(t)//60:02}:{int(t)%60:02}'

def render(path,title,url,method,intro,steps):
    import reportlab
    folder=Path(reportlab.__file__).parent/'fonts'
    for font,face in [('Body','Vera.ttf'),('Bold','VeraBd.ttf')]:
        pdfmetrics.registerFont(TTFont(font,str(folder/face)))
    w,h=A4
    pdf=canvas.Canvas(str(path),pagesize=A4)
    pdf.setTitle(intro['assunto'])
    ink,teal,gray='#122F47','#006F66','#476277'
    def text(x,y,s,size=12,font='Body',color=ink):
        pdf.setFillColor(color)
        pdf.setFont(font,size)
        pdf.drawString(x,y,s)
    def page(name):
        pdf.setFillColor(teal)
        pdf.rect(46,h-54,24,7,fill=1,stroke=0)
        text(79,h-54,'GUIA DE VÍDEO',10,'Bold',teal)
        text(391,h-54,name,10,'Bold',gray)
        pdf.setStrokeColor('#CCDCE0')
        pdf.line(46,58,w-46,58)
        text(46,36,'Video2PDF  /  IA  /  '+method,9,'Body',gray)
        text(w-73,36,f'{pdf.getPageNumber():02}',10,'Bold')
    def block(y,s,size=13,font='Body',color=ink):
        for line in simpleSplit(s,font,size,w-92):
            while line:
                n=len(line)
                while pdfmetrics.stringWidth(line[:n],font,size)>w-92: n-=1
                if y<83:
                    pdf.showPage()
                    page('CONTINUAÇÃO')
                    y=h-100
                text(46,y,line[:n],size,font,color)
                y-=size*1.38
                line=line[n:]
        return y
    page('VISÃO GERAL')
    y=block(725,intro['assunto'],29,'Bold')-5
    y=block(y,intro['objetivo'],15)-23
    if intro['preparo']:
        y=block(y,'Antes de começar',12,'Bold',teal)
        y=block(y,intro['preparo'])-23
    y=block(y,'Etapas do guia',16,'Bold',teal)-10
    for i,s in enumerate(steps,1):
        if y<150:
            pdf.showPage()
            page('ETAPAS')
            y=740
        label=s['titulo']
        while pdfmetrics.stringWidth(label,'Bold',12)>390: label=label[:-2]+'…'
        text(46,y,f'{i:02}',12,'Bold',teal)
        text(82,y,label,12,'Bold')
        text(495,y,stamp(s['quadro']),11,'Body',gray)
        pdf.linkRect('',str(i),(46,y-7,w-46,y+16),relative=0,thickness=0)
        y-=34
    y=block(y-15,'Vídeo de origem' if url else 'Arquivo de origem',12,'Bold',teal)
    y=block(y,title,12)
    if url:
        y=block(y,url,10,'Body',teal)
        pdf.linkURL(url,(46,y,w-46,y+27))
    block(y-14,'Selecione uma etapa para abrir a página correspondente. Revise detalhes importantes no vídeo antes de compartilhar o guia.',11,'Body',gray)
    for i,s in enumerate(steps,1):
        pdf.showPage()
        pdf.bookmarkPage(str(i))
        pdf.addOutlineEntry(s['titulo'],str(i))
        page(f'PASSO  {i:02}  /  {len(steps):02}')
        t=s['quadro']
        text(46,743,stamp(t)+('    Abrir no YouTube' if url else '    No vídeo'),11,'Bold',teal)
        if url: pdf.linkURL(url+f'&t={t}s',(46,736,215,760))
        y=block(704,s['titulo'],23,'Bold')-6
        from PIL import Image
        with Image.open(s['foto']) as im:
            scale=min((w-92)/im.width,238/im.height)
            iw,ih=im.width*scale,im.height*scale
        pdf.drawImage(str(s['foto']),(w-iw)/2,y-ih,iw,ih)
        y=block(y-ih-18,s['legenda'],10,'Body',gray)-17
        for key,label in [('acao','Como fazer'),('motivo','Por que funciona'),('confira','Como conferir'),('duvida','Ponto a confirmar')]:
            if not s[key]: continue
            if y<135:
                pdf.showPage()
                page(f'PASSO  {i:02}  /  {len(steps):02}')
                y=740
            y=block(y,label,12,'Bold',teal)
            y=block(y,s[key],12)-9
    pdf.save()


def preparar(origem,saida):
    import av
    from PIL import Image,ImageDraw
    # Uma pasta nova por pedido impede misturar quadros de vídeos distintos.
    saida.mkdir(mode=0o700,parents=True,exist_ok=False)
    with tempfile.TemporaryDirectory() as tmp:
        url=''
        if '://' not in origem and Path(origem).is_file():
            video=audio=Path(origem)
            titulo=video.stem
            falas=srt(video.with_suffix('.srt'))
        else:
            url=youtube(origem)
            video,titulo,falas,audio=download(url,Path(tmp),print)
        metodo='Legendas e imagens'
        if not falas:
            metodo='Somente imagens'
            if '--transcrever' in sys.argv:
                falas=speech(audio,print)
                if falas: metodo='Transcrição automática e imagens'
        fotos=[]
        with av.open(str(video)) as c:
            v=c.streams.video[0]
            tempo=float(v.duration*v.time_base if v.duration else (c.duration or 0)/av.time_base)
            if not 0<tempo<=3600: raise ValueError('Envie um trecho de até uma hora.')
            zero=v.start_time or 0
            for t in range(0,int(tempo+.999),2 if tempo<60 else 6):
                c.seek(zero+int(t/v.time_base),stream=v)
                f=next((f for f in c.decode(v) if f.pts is not None and (f.pts-zero)*v.time_base>=t-.04),None)
                if f is None: continue
                pic=f.to_image()
                pic.thumbnail((1440,1080))
                pic.save(saida/f'{t}.jpg',quality=91)
                fotos.append(t)
        if not fotos: raise ValueError('Não há quadros disponíveis.')
        # Folhas de contato reduzem o número de imagens enviadas à análise.
        for i in range(0,len(fotos),12):
            folha=Image.new('RGB',(1116,940),'#10283b')
            g=ImageDraw.Draw(folha)
            for j,t in enumerate(fotos[i:i+12]):
                x,y=j%3*372,j//3*235
                with Image.open(saida/f'{t}.jpg') as pic:
                    pic.thumbnail((368,207))
                    folha.paste(pic,(x,y))
                g.text((x+6,y+209),f'{t} s  |  {stamp(t)}',fill='white',font_size=17)
            folha.save(saida/f'folha-{i//12:03}.jpg',quality=88)
        dados=dict(titulo=titulo,url=url,metodo=metodo,segundos=fotos,falas=falas)
        (saida/'fonte.json').write_text(json.dumps(dados,ensure_ascii=False),encoding='utf8')
        print(metodo,len(fotos),'imagens')

def publicar(pasta):
    def ler(nome): return json.loads((pasta/nome).read_text(encoding='utf-8-sig'))
    fonte=ler('fonte.json')
    guia=ler('roteiro.json')
    passos=guia['passos']
    if not passos or len(passos)>150: raise ValueError('Use entre 1 e 150 etapas.')
    anterior=-1
    def validar(obj,nomes):
        for campo in nomes.split():
            s=obj[campo]
            if not isinstance(s,str) or len(s)>400 or (not s.strip() and campo not in ('duvida','preparo')):
                raise ValueError('Confira o campo '+campo)
    validar(guia,'assunto objetivo preparo')
    for s in passos:
        validar(s,'titulo acao motivo confira legenda duvida')
        t=s['quadro']
        if type(t)!=int or t not in fonte['segundos'] or t<anterior:
            raise ValueError('Quadro inválido ou fora de ordem')
        anterior=t
        # Nunca aceite um caminho de imagem informado pelo modelo.
        s['foto']=pasta/f'{t}.jpg'
        if not s['foto'].is_file() or s['foto'].is_symlink(): raise ValueError('Imagem ausente')
    link=youtube(fonte['url']) if fonte['url'] else ''
    render(pasta/'Guia.pdf',fonte['titulo'][:180],link,fonte['metodo'],guia,passos)
    print(pasta/'Guia.pdf')

if __name__=='__main__':
    if sys.argv[1]=='verificar':
        import av, yt_dlp, faster_whisper, shutil
        from PIL import Image
        if not shutil.which('node'): raise SystemExit('Instale o Node.js 24 para o YouTube.')
        print('Dependências locais disponíveis.', av.__version__, yt_dlp.version.__version__)
    elif sys.argv[1]=='preparar': preparar(sys.argv[2],Path(sys.argv[3]))
    elif sys.argv[1]=='publicar': publicar(Path(sys.argv[2]))
    else: raise ValueError('Use preparar ou publicar.')

