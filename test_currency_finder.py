import json, os, subprocess, time, urllib.request
ROOT=os.path.dirname(os.path.abspath(__file__))
def test_data():
    d=json.load(open(os.path.join(ROOT,'data/countries.json')))
    assert len(d['countries'])>170
    usa=[c for c in d['countries'] if c['id']=='USA'][0]
    assert usa['currencies'][0]['code']=='USD' and usa['currencies'][0]['denominations']
    gbr=[c for c in d['countries'] if c['id']=='GBR'][0]
    assert gbr['currencies'][0]['code']=='GBP'
def test_html():
    h=open(os.path.join(ROOT,'index.html')).read()
    for s in ['worth more','worth less','Coins','api/rates','Awake']:
        assert s in h, s
    assert 'satellite' not in h.lower() and 'terrain' not in h.lower()
    for s in ['launcher-service-ready',"ready:'currency'",'clipRing',
              'body.embedded #top','0.45*(180/Math.PI)',
              'width:100%;height:100%','id="names"','updateNames',
              'body.zoomed #names','body.embedded #legend','labelBox']:
        assert s in h, s
if __name__=='__main__':
    test_data(); test_html(); print('ok')
