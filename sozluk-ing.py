# Ebrar 'ın basit sözlük programı
def ceviri(*args,**kwargs):
    for kelime in args:
        print ("{:<10}={}".format(kelime,kwargs.get(kelime,"kelime bulunamadı")))

kelimeler = {
    "dayanıklılık":"resilience",
    "hırs" :"ambition",
    "ilham":"inspiration",
    "disiplin":"discipline",
    "uyum":"harmony",
    "merak":"curiosity",
    "potansiyel" :"potential",
    "strateji":"strategy",
    "vizyon" :"vision",
    "amaç" :"purpose"
}
print("kelime giriniz")
sözcük=input ("sözcük giriniz:")
ceviri (sözcük,**kelimeler )
