"""Regressões locais com um vídeo criado em memória, sem rede e sem usar cota de IA."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] /
                      'plugins/video2pdf/skills/video2pdf/scripts'))
import guia
import av
from PIL import Image


class TestPlugin(unittest.TestCase):
    def test_url(self):
        self.assertEqual(guia.youtube('https://youtu.be/h7BRKqnGOcw?t=30'),
                         'https://www.youtube.com/watch?v=h7BRKqnGOcw')
        with self.assertRaises(ValueError):
            guia.youtube('https://outro.example/watch?v=h7BRKqnGOcw')

    def test_video_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            video = Path(tmp)/'lição.mp4'
            out = Path(tmp)/'guia'
            with av.open(str(video), 'w') as stream:
                encoder = stream.add_stream('libx264', rate=1)
                encoder.width, encoder.height = 320, 240
                for color in ('blue','blue','green','green'):
                    frame = av.VideoFrame.from_image(Image.new('RGB',(320,240),color))
                    for packet in encoder.encode(frame):
                        stream.mux(packet)
                for packet in encoder.encode():
                    stream.mux(packet)
            video.with_suffix('.srt').write_text('1\n00:00:00,000 --> 00:00:03,000\nLição\n',encoding='utf8')
            guia.preparar(str(video),out)
            data = json.loads((out/'fonte.json').read_text(encoding='utf8'))
            self.assertEqual(data['segundos'],[0,2])
            self.assertEqual(data['falas'][0][1],'Lição')
            with self.assertRaises(FileExistsError):
                guia.preparar(str(video),out)
            step = dict(quadro=2,titulo='Cor',acao='Veja a mudança',motivo='Comparação',
                        confira='Verde',legenda='Tela verde',duvida='')
            script = dict(assunto='Cores',objetivo='Comparar',preparo='',passos=[step])
            def render():
                (out/'roteiro.json').write_text(json.dumps(script),encoding='utf8')
                guia.publicar(out)
            render()
            self.assertTrue((out/'Guia.pdf').read_bytes().startswith(b'%PDF-'))
            step['quadro'] = 99
            with self.assertRaises(ValueError):
                render()
