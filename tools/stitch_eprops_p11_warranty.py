from pathlib import Path
from PIL import Image
import sys,json
folder=Path(sys.argv[1])
for key in ['P11-Warranty-journey','P11-Warranty-return']:
 for width,name in [(1440,'Desktop'),(390,'Mobile')]:
    d=json.loads((folder/f'{key}-{width}.json').read_text())
    result=Image.new('RGB',(d['width'],d['height']))
    y=0
    for part in d['parts']:
        assert part['y']==y
        with Image.open(part['file']) as shot:
            left,top=part['left'],part['cropTop']
            right,bottom=left+part['width'],top+part['height']
            assert 0<=left<right<=shot.width and 0<=top<bottom<=shot.height
            result.paste(shot.convert('RGB').crop((left,top,right,bottom)),(0,y))
        y+=part['height']
    assert y==d['height']
    result.save(folder/f'{key}-{name}.jpg',quality=88)
