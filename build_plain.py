# index.html -> plain.html (원주삼성/날짜 없는 버전). index.html 고친 뒤 다시 실행.
s=open('index.html',encoding='utf-8').read()
s=s.replace('<link rel="manifest" href="manifest.json">','<link rel="manifest" href="manifest-plain.json"><script>window.PB_PLAIN=true</script><style>.org{display:none!important}.plainonly{display:inline!important}</style>',1)
s=s.replace('<title>산타 포토부스</title>','<title>크리스마스 포토부스</title>',1)
assert 'PB_PLAIN=true' in s
open('plain.html','w',encoding='utf-8').write(s)
