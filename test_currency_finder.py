import json, os, subprocess, time, urllib.request
ROOT=os.path.dirname(os.path.abspath(__file__))
def test_data():
    d=json.load(open(os.path.join(ROOT,'data/countries.json')))
    assert len(d['countries'])>170
    usa=[c for c in d['countries'] if c['id']=='USA'][0]
    assert usa['currencies'][0]['code']=='USD' and usa['currencies'][0]['denominations']
    gbr=[c for c in d['countries'] if c['id']=='GBR'][0]
    assert gbr['currencies'][0]['code']=='GBP' and gbr['currencies'][0]['denominations']
    rus=[c for c in d['countries'] if c['id']=='RUS'][0]
    assert rus['currencies'][0]['code']=='RUB' and rus['currencies'][0]['denominations']
    codes={}
    for c in d['countries']:
        for cur in c['currencies']:
            codes[cur['code']]=cur
    with_den=sum(1 for cur in codes.values() if cur.get('denominations'))
    assert with_den>=45, with_den  # curated majors; rest show "not listed"
def test_html():
    h=open(os.path.join(ROOT,'index.html')).read()
    for s in ['worth more','worth less','Coins','api/rates','Awake']:
        assert s in h, s
    assert 'satellite' not in h.lower() and 'terrain' not in h.lower()
    for s in ['launcher-service-ready',"ready:'currency'",'clipRing',
              'body.embedded #top','0.60*(180/Math.PI)',
              'width:100%;height:100%','id="names"','updateNames',
              'body.zoomed #names','body.embedded #legend','labelBox',
              # Dec 25: limb-arc clipping, densified borders, sheet layout
              'function densify','arc(pending,entry)','firstEntry',
              'conv-summary','justify-content:center','flex-wrap:nowrap',
              'Coins &amp; notes not listed','left:12px']:
        assert s in h, s
if __name__=='__main__':
    test_data(); test_html(); print('ok')
