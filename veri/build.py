# -*- coding: utf-8 -*-
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import d1, d2
OUT=sys.argv[1]
INK="0B2545"; ACC="2B8FB8"; ICE="EAF4F9"
F=lambda **k: Font(name="Arial", size=10, **k)
HF=Font(name="Arial", size=10, bold=True, color="FFFFFF")
HFILL=PatternFill("solid", fgColor=INK)
YEL=PatternFill("solid", fgColor="FFF2CC"); RED=PatternFill("solid", fgColor="FADBD8")
thin=Side(style="thin", color="D5DEE6"); BR=Border(bottom=thin)
wb=Workbook()
def sheet(name, heads, rows, widths, link_col=None, status_col=None, numfmt=None):
    ws=wb.create_sheet(name)
    ws.append(heads)
    for c in ws[1]:
        c.font=HF; c.fill=HFILL; c.alignment=Alignment(vertical="center", wrap_text=True)
    ws.row_dimensions[1].height=30
    for r in rows:
        ws.append(list(r))
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font=F(); c.alignment=Alignment(vertical="top", wrap_text=True); c.border=BR
        if link_col is not None:
            c=row[link_col]
            if c.value and str(c.value).startswith("http"):
                c.hyperlink=c.value; c.font=F(color="0563C1", underline="single")
        if status_col is not None:
            s=row[status_col].value
            if s==d2.TEYIT:
                for c in row: c.fill=RED
            elif s==d2.KISMI:
                row[status_col].fill=YEL
        for c in row:
            if isinstance(c.value,str) and "TEYİT GEREKİR" in c.value: c.fill=RED
    if numfmt:
        for col,fmt in numfmt.items():
            for row in ws.iter_rows(min_row=2):
                if isinstance(row[col].value,(int,float)): row[col].number_format=fmt
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes="B2"; ws.auto_filter.ref=ws.dimensions
    ws.sheet_view.showGridLines=False
    return ws
STAR_OK={"Hilton Samarkand Regency (Silk Road Samarkand)","Silk Road by Minyoun (Silk Road Samarkand)","Savitsky Plaza (Silk Road Samarkand)","Lia! by Minyoun Stars of Ulugbek (Silk Road Samarkand)","Mövenpick Samarkand","Farovon Khiva Hotel","Asia Khiva Hotel","Orient Star Khiva"}
otel=[(r[0],r[1],(r[2] if r[0] in STAR_OK else ""))+r[3:] for r in d2.OTEL]
sheet("Oteller",["Otel","Şehir","Yıldız (kaynakta yazan)","Adres","Telefon","E-posta / web","Oda sayısı","En büyük salon","Not","Kaynak","Durum"],otel,[38,12,10,34,24,30,9,34,48,40,14],9,10)
sheet("Salonlar",["Mekân","Şehir","Salon","Alan (m²)","Kapasite","Not","Kaynak","Durum"],d2.SALON,[36,12,34,10,36,50,40,14],6,7,{3:'#,##0.#'})
sheet("Restoranlar",["Restoran","Şehir","Mutfak","Adres","Telefon","Çalışma saati","Not","Kaynak","Durum"],d2.REST,[34,12,24,36,30,14,40,40,14],7,8)
tren=[r+(d2.KISMI,) for r in d1.TREN]
sheet("Tren",["Tren türü","Sefer no","Kalkış","Varış","Kalkış saati","Varış saati","Günler","Kaynak","Durum"],tren,[28,9,12,12,11,12,48,40,14],7,8)
sheet("Tren fiyatı",["Güzergâh","Sınıf","Fiyat (UZS)","Geçerlilik","Kaynak"],d1.TREN_FIYAT,[24,12,14,26,40],4,None,{2:'#,##0'})
sheet("Uçuşlar",["Havayolu","Güzergâh","Sıklık","Sefer ve saatler","Not","Kaynak"],d1.UCUS,[18,30,34,70,40,40],5)
sheet("Gezi yerleri",["Yer","Şehir","Giriş ücreti","Para birimi","Not","Kaynak","Durum"],d2.GEZI,[32,12,12,10,70,40,14],5,6,{2:'#,##0'})
acil=[r+((d2.TEYIT if "TEYİT" in r[4] else d2.OK),) for r in d1.ACIL]
sheet("Acil ve temsilcilik",["Tür","Ad","Şehir","Adres","Telefon","E-posta / web","Not","Kaynak","Durum"],acil,[13,40,12,36,36,32,50,40,14],7,8)
sheet("Firmalar",["Firma","Sektör","Şehir / bölge","Ürün","Web","Kurumsal telefon","Not","Kaynak","Durum"],d2.FIRMA,[36,22,28,44,24,18,50,40,14],7,8)
sheet("Kuruluşlar",["Kuruluş","Tür","Adres","Telefon","E-posta / web","Not","Kaynak","Durum"],d2.KURUM,[44,20,40,24,30,46,40,14],6,7)
fuar=[r+(d1.SRC_FUAR,) for r in d1.FUAR]
sheet("Fuarlar 2027",["Fuar","Tarih","Şehir","Konu","Kaynak"],fuar,[40,16,12,50,40],4)
tatil=[r+(d1.SRC_TATIL,) for r in d1.TATIL]
sheet("Tatiller 2027",["Tarih","Gün","Tatil","Kaynak"],tatil,[14,14,70,40],3)
sheet("Genel bilgi",["Konu","Bilgi","Kaynak"],d1.GENEL+d2.GENEL2,[34,100,40],2)
# Özet
ws=wb["Sheet"]; ws.title="Özet"; ws.sheet_view.showGridLines=False
ws["A1"]="event360 UZ · platform verisi"; ws["A1"].font=Font(name="Arial",size=16,bold=True,color=INK)
ws["A2"]="Toplama tarihi: 21–22.12.2026. Tüm satırlar internetten alındı; her satırın kaynağı kendi sayfasındaki Kaynak sütununda."; ws["A2"].font=F(color="5B6B7D")
ws["A4"]="Sayfa"; ws["B4"]="Kayıt sayısı"; ws["C4"]="İçerik"
for c in ws[4]: c.font=HF; c.fill=HFILL
desc=[("Oteller","Taşkent, Semerkant, Buhara, Hiva otelleri; adres, telefon, salon"),
("Salonlar","Kongre merkezi ve otel salonları; alan ve kapasite"),
("Restoranlar","Grup yemeği için restoranlar; adres, telefon, saat"),
("Tren","Afrosiyob ve diğer tren saatleri"),
("Tren fiyatı","Afrosiyob bilet fiyatları (01.02.2026 tarifesi)"),
("Uçuşlar","İstanbul–Özbekistan seferleri"),
("Gezi yerleri","Giriş ücretleri"),
("Acil ve temsilcilik","112, büyükelçilik, konsolosluk, müşavirlik, hastaneler"),
("Firmalar","Sektöre göre gerçek Özbek firmaları (kişi verisi yok)"),
("Kuruluşlar","Oda, birlik, bakanlık, fuar düzenleyici"),
("Fuarlar 2027","Taşkent fuar takvimi"),
("Tatiller 2027","Resmî tatiller"),
("Genel bilgi","Vize, kur, Türk sermayeli firma sayıları")]
for i,(n,dsc) in enumerate(desc, start=5):
    ws.cell(i,1,n).font=F(color="0563C1",underline="single"); ws.cell(i,1).hyperlink=f"#'{n}'!A1"
    ws.cell(i,2,f"=COUNTA('{n}'!A:A)-1").font=F(); ws.cell(i,3,dsc).font=F()
    for c in ws[i]: c.border=BR
t=5+len(desc)
ws.cell(t,1,"Toplam").font=F(bold=True); ws.cell(t,2,f"=SUM(B5:B{t-1})").font=F(bold=True)
r=t+2
ws.cell(r,1,"Durum sütunu").font=F(bold=True)
leg=[("Kaynakta var","Satırdaki bilgiler kaynak sayfada aynen yazıyor.",None),
("Kısmi","Kaynak bazı alanları vermiyor (ör. telefon) veya kaynak eski/yaklaşık. Kullanmadan önce eksikleri tamamlayın.",YEL),
("Teyit gerekir","Bilgi resmî kaynaktan doğrulanamadı. Platforma girmeden önce arayıp doğrulayın.",RED)]
for j,(a,b,fill) in enumerate(leg, start=r+1):
    ws.cell(j,1,a).font=F(); ws.cell(j,3,b).font=F()
    if fill: ws.cell(j,1).fill=fill
r=r+len(leg)+2
ws.cell(r,1,"Notlar").font=F(bold=True)
notes=["Kişi verisi yok: yalnız kurumların herkese açık adres, telefon ve web bilgisi toplandı.",
"Tren saatleri gezi acentesi sitelerinden alındı; sayfalarda geçerlilik tarihi yok. Bilet almadan önce demiryolu bilet sitesinden teyit edin.",
"Otel fiyatları toplanmadı (Silk Road Samarkand için yalnız 2023 etkinlik fiyatı var); fiyat için otellerden teklif istenmeli.",
"Ramazan ve Kurban Bayramı tarihleri ay takvimine bağlıdır, kesin tarih kararnameyle açıklanır.",
"Bu dosyadaki veri prototipe henüz işlenmedi."]
for j,n in enumerate(notes, start=r+1): ws.cell(j,1,n).font=F()
ws.column_dimensions["A"].width=24; ws.column_dimensions["B"].width=13; ws.column_dimensions["C"].width=90
wb.move_sheet("Özet", offset=-len(wb.sheetnames)+1)
wb.save(OUT)
