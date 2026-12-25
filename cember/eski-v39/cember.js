/* ================= Organizasyon çemberi (#uz-cember) =================
   Ortada organizasyon mekânı, çevresinde dönen başlık halkası, solda etkinlik kartı, sağda kutucuklar ve adımlar.
   Başlıklar ve kutucuklar ROUTES gruplarından okunur (menü değişirse çember de değişir). */
IK.cember='<circle cx="12" cy="12" r="9"/><circle class="af" cx="12" cy="12" r="3.4"/><path class="a" d="M12 3v2.6M21 12h-2.6M12 21v-2.6M3 12h2.6"/>';
IK.cmplay='<path class="af" d="M8 5.5v13l10.5-6.5z"/>';IK.cmpause='<path d="M8.5 5.5v13M15.5 5.5v13"/>';
Object.assign(D,{
 cm_sim:T4('Simülasyonu başlat','Simulyatsiyani boshlash','Запустить симуляцию','Start simulation'),
 cm_simt:T4('Simülasyon','Simulyatsiya','Симуляция','Simulation'),
 cm_pause:T4('Duraklat','Toʻxtatib turish','Пауза','Pause'),
 cm_play:T4('Devam et','Davom etish','Продолжить','Resume'),
 cm_rst:T4('Baştan başlat','Boshidan boshlash','Начать сначала','Restart'),
 cm_end:T4('Bitir','Tugatish','Завершить','End'),
 cm_spd:T4('Hız','Tezlik','Скорость','Speed'),
 cm_simn:T4('Etkinlik baştan sona oynar. Kayıtlar değişmez.','Tadbir boshidan oxirigacha oʻynaydi. Yozuvlar oʻzgarmaydi.','Мероприятие проигрывается от начала до конца. Записи не меняются.','The event plays from start to finish. Records do not change.'),
 cm_done:T4('adım bitti','qadam tugadi','шагов готово','steps done'),
 'uz-cember':T4('Organizasyon çemberi','Tashkilot doirasi','Круг организации','Organisation wheel'),
 s_cember:T4('Etkinlik kartını açın, gerekenleri seçin, adımları sırayla bitirin.','Tadbir kartasini oching, keraklilarni tanlang, qadamlarni ketma-ket yakunlang.','Откройте карточку мероприятия, выберите нужное и пройдите шаги по порядку.','Open the event card, pick what you need, finish the steps in order.'),
 cm_evc:T4('Etkinlik kartı','Tadbir kartasi','Карточка мероприятия','Event card'),
 cm_open:T4('Kartı aç','Kartani ochish','Открыть карточку','Open card'),
 cm_ready:T4('hazır','tayyor','готово','ready'),
 cm_steps:T4('adım','qadam','шагов','steps'),
 cm_now:T4('Şimdiki adım','Hozirgi qadam','Текущий шаг','Current step'),
 cm_goto:T4('Şimdiye git','Hozirgiga oʻtish','К текущему шагу','Go to current'),
 cm_s0:T4('Başlamadı','Boshlanmagan','Не начато','Not started'),
 cm_s1:T4('Sürüyor','Davom etmoqda','В работе','In progress'),
 cm_s2:T4('Bitti','Tugadi','Готово','Done'),
 cm_ph:T4('Başlık','Boʻlim','Раздел','Section'),
 cm_box:T4('kutucuk','quti','блоков','boxes'),
 cm_sel:T4('seçili','tanlangan','выбрано','selected'),
 cm_hint:T4('Bu etkinlik için gerekenleri seçin. Seçtikleriniz mekâna ve çembere eklenir.','Ushbu tadbir uchun keraklilarni tanlang. Tanlanganlar maydon va doiraga qoʻshiladi.','Выберите, что нужно этому мероприятию. Выбранное появится на площадке и на круге.','Pick what this event needs. Your picks appear in the venue and on the wheel.'),
 cm_add:T4('Etkinliğe ekle','Tadbirga qoʻshish','Добавить в мероприятие','Add to event'),
 cm_rem:T4('Etkinlikten çıkar','Tadbirdan chiqarish','Убрать из мероприятия','Remove from event'),
 cm_req:T4('Her etkinlikte gerekli','Har bir tadbirda kerak','Нужно в каждом мероприятии','Needed in every event'),
 cm_scr:T4('Ekranı aç','Ekranni ochish','Открыть экран','Open screen'),
 cm_prev:T4('Geri','Orqaga','Назад','Back'),
 cm_next:T4('İleri','Oldinga','Далее','Next'),
 cm_added:T4('etkinliğe eklendi','tadbirga qoʻshildi','добавлено в мероприятие','added to the event'),
 cm_removed:T4('etkinlikten çıkarıldı','tadbirdan chiqarildi','убрано из мероприятия','removed from the event'),
 cm_note:T4('Adım durumu örnektir: etkinlik aşamasından başlar, siz işaretledikçe değişir.','Qadam holati namunaviy: tadbir bosqichidan boshlanadi, belgilaganingiz sari oʻzgaradi.','Статус шагов примерный: берётся из этапа мероприятия и меняется по вашим отметкам.','Step status is a sample: it starts from the event stage and changes as you tick.'),
 cm_all:T4('Organizasyon tamam','Tashkilot tayyor','Организация готова','Organisation complete'),
 cm_off:T4('Bu etkinlikte seçili değil','Bu tadbirda tanlanmagan','Не выбрано для этого мероприятия','Not selected for this event'),
 cm_venue:T4('Organizasyon mekânı','Tadbir maydoni','Площадка мероприятия','Event venue'),
 cm_stage:T4('Aşama','Bosqich','Этап','Stage'),
 cm_noev:T4('Önce bir etkinlik kartı açın.','Avval tadbir kartasini oching.','Сначала создайте карточку мероприятия.','Open an event card first.'),
});
ICON['uz-cember']='cember';SUBK['uz-cember']='s_cember';
ROUTES.splice(1,0,['uz-cember','cember',null]);
Object.keys(RA_).forEach(k=>{if(!RA_[k].includes('uz-cember'))RA_[k].push('uz-cember')});
if(MS.fin&&!MS.fin.includes('uz-cember'))MS.fin.push('uz-cember');

/* Kutucuk adımları: [aşama (ST sırası), o aşamadayken bitmiş adım sayısı, adımlar] */
const CMS_={
 'uz-etkinlik':[0,2,[T4('Etkinlik kartını aç: ad, şehir, tarih','Tadbir kartasini oching: nom, shahar, sana','Создайте карточку: название, город, даты','Open the event card: name, city, date'),T4('Türü ve kaynağı seç','Turi va manbasini tanlang','Выберите тип и источник','Pick the type and source'),T4('Gerekli modülleri işaretle','Kerakli modullarni belgilang','Отметьте нужные модули','Tick the modules you need')]],
 'uz-evren':[0,1,[T4('Sektöre göre Türk firmalarını süz','Tarmoq boʻyicha turk firmalarini saralang','Отберите турецкие компании по отрасли','Filter Turkish firms by sector'),T4('Özbek alıcı havuzunu doğrula','Oʻzbek xaridorlar bazasini tekshiring','Проверьте базу узбекских покупателей','Verify the Uzbek buyer pool'),T4('Aday listeyi etkinliğe bağla','Nomzodlar roʻyxatini tadbirga bogʻlang','Привяжите список кандидатов к мероприятию','Link the shortlist to the event')]],
 'uz-teklif':[1,1,[T4('Gider kalemlerini topla','Xarajat moddalarini yigʻing','Соберите статьи расходов','Collect the cost items'),T4('Kâr payını ekle, fiyatı gör','Foyda ulushini qoʻshing, narxni koʻring','Добавьте маржу и получите цену','Add the margin, see the price'),T4('Onaya gönder, dosyayı kuruluşa ilet','Tasdiqqa yuboring, faylni tashkilotga joʻnating','Отправьте на согласование и файл заказчику','Send for approval, share the file')]],
 'uz-sponsor':[2,1,[T4('Sponsor paketlerini belirle','Homiylik paketlarini belgilang','Определите спонсорские пакеты','Define the sponsor packages'),T4('Sponsor adaylarına teklif gönder','Homiy nomzodlariga taklif yuboring','Отправьте предложения спонсорам','Send offers to sponsors'),T4('Logo ve görünürlük teslimlerini izle','Logo va koʻrinish majburiyatlarini kuzating','Контролируйте логотипы и обязательства','Track logos and deliverables')]],
 'uz-cagri':[3,1,[T4('Arama listesini hazırla','Qoʻngʻiroqlar roʻyxatini tayyorlang','Подготовьте список звонков','Build the call list'),T4('Alıcıları ara, katılımı teyit et','Xaridorlarga qoʻngʻiroq qiling, ishtirokni tasdiqlang','Обзвоните покупателей, подтвердите участие','Call buyers, confirm attendance'),T4('Tanıtım kartını ve mesajı gönder','Tanishtiruv kartasi va xabarni yuboring','Отправьте карточку и сообщение','Send the intro card and message')]],
 'uz-riza':[3,1,[T4('Kişi verisi rızalarını topla','Shaxsiy maʼlumot roziliklarini yigʻing','Соберите согласия на обработку данных','Collect the data consents'),T4('Davet mektubu ve vize belgelerini hazırla','Taklifnoma va viza hujjatlarini tayyorlang','Подготовьте приглашения и визовые документы','Prepare invitation and visa papers'),T4('Eksik belgeleri tamamla','Yetishmayotgan hujjatlarni toʻldiring','Закройте недостающие документы','Close the missing documents')]],
 'uz-program':[4,1,[T4('Eşleştirme motorunu çalıştır','Moslashtirish motorini ishga tushiring','Запустите подбор пар','Run the matching engine'),T4('15 dk görüşme programını kur','15 daqiqalik uchrashuv dasturini tuzing','Составьте программу встреч по 15 минут','Build the 15-minute meeting schedule'),T4('Programı onaya gönder','Dasturni tasdiqqa yuboring','Отправьте программу на согласование','Send the program for approval'),T4('Kioska aktar','Kioskka oʻtkazing','Передайте в киоск','Publish to the kiosk')]],
 'uz-akis':[4,2,[T4('Şablondan gün akışını kur','Shablondan kun tartibini tuzing','Соберите программу дня по шаблону','Build the day flow from a template'),T4('Salon ve saat çakışmalarını gider','Zal va vaqt toʻqnashuvlarini bartaraf eting','Уберите пересечения залов и времени','Clear room and time clashes'),T4('Kioska aktar','Kioskka oʻtkazing','Передайте в киоск','Publish to the kiosk')]],
 'uz-gorev':[4,1,[T4('Görevleri ekibe dağıt','Vazifalarni jamoaga taqsimlang','Распределите задачи по команде','Assign tasks to the team'),T4('Son tarihleri izle','Muddatlarni kuzating','Следите за сроками','Watch the deadlines'),T4('Geciken işleri kapat','Kechikkan ishlarni yoping','Закройте просроченные задачи','Close overdue items')]],
 'uz-lojistik':[4,2,[T4('Otel ve oda bloklarını ayır','Mehmonxona va xona bloklarini band qiling','Забронируйте отель и блок номеров','Book the hotel and room blocks'),T4('Yemek planını ve restoranları seç','Ovqatlanish rejasi va restoranlarni tanlang','Выберите рестораны и план питания','Pick restaurants and the meal plan'),T4('Transferleri ve araçları planla','Transfer va transportni rejalashtiring','Спланируйте трансферы и транспорт','Plan transfers and vehicles')]],
 'uz-numune':[4,0,[T4('Numune listesini topla','Namunalar roʻyxatini yigʻing','Соберите список образцов','Collect the sample list'),T4('Kargo ve gümrük belgelerini hazırla','Yuk va bojxona hujjatlarini tayyorlang','Подготовьте груз и таможенные документы','Prepare cargo and customs papers'),T4('Teslimi mekânda teyit et','Yetkazilganini joyida tasdiqlang','Подтвердите доставку на площадке','Confirm delivery at the venue')]],
 'uz-mekan':[4,3,[T4('Salonu seç ve rezerve et','Zalni tanlang va band qiling','Выберите и забронируйте зал','Choose and reserve the hall'),T4('Tercümanları ata','Tarjimonlarni tayinlang','Назначьте переводчиков','Assign interpreters'),T4('Simültane kulaklıkları ayır','Sinxron tarjima quloqchinlarini ajrating','Зарезервируйте гарнитуры синхроперевода','Reserve interpretation headsets')]],
 'uz-alan':[4,0,[T4('Oturma düzenini seç','Oʻtirish tartibini tanlang','Выберите рассадку','Pick the seating layout'),T4('Backdrop, roll-up ve standları yerleştir','Backdrop, roll-up va stendlarni joylashtiring','Разместите бэкдроп, ролл-апы и стенды','Place backdrop, roll-ups and stands'),T4('Kurulum kontrolünü tamamla','Oʻrnatish nazoratini yakunlang','Завершите проверку монтажа','Finish the set-up check')]],
 'uz-gezi':[4,1,[T4('Gezi şehirlerini ve gün sayısını seç','Sayohat shaharlari va kunlar sonini tanlang','Выберите города и число дней','Pick tour cities and days'),T4('Afrosiyob biletlerini al','Afrosiyob chiptalarini oling','Купите билеты на «Афросиаб»','Buy the Afrosiyob tickets'),T4('Gezi programını PDF olarak gönder','Sayohat dasturini PDF qilib yuboring','Отправьте программу поездки в PDF','Send the tour program as PDF')]],
 'uz-rehber':[4,0,[T4('Rehberi ata','Gidni tayinlang','Назначьте гида','Assign the guide'),T4('Sağlık güvencesi paketini seç','Sogʻliq kafolati paketini tanlang','Выберите пакет медицинской защиты','Pick the health cover package'),T4('Katılımcı listesini sigortaya bildir','Ishtirokchilar roʻyxatini sugʻurtaga yuboring','Передайте список участников страховщику','Send the participant list to the insurer')]],
 'uz-katalog':[4,1,[T4('Firma logo ve bilgilerini topla','Firma logotipi va maʼlumotlarini yigʻing','Соберите логотипы и данные компаний','Collect firm logos and details'),T4('Kataloğu dört dilde oluştur','Katalogni toʻrt tilda tayyorlang','Сформируйте каталог на четырёх языках','Build the catalogue in four languages'),T4('Online linki paylaş, baskıya gönder','Onlayn havolani ulashing, bosmaga yuboring','Поделитесь ссылкой и отправьте в печать','Share the link, send to print')]],
 'uz-telegram':[4,0,[T4('Botu etkinliğe bağla','Botni tadbirga ulang','Подключите бота к мероприятию','Connect the bot to the event'),T4('Firmalara kendi programını gönder','Firmalarga oʻz dasturini yuboring','Отправьте компаниям их программу','Send each firm its own program'),T4('Hatırlatmaları aç','Eslatmalarni yoqing','Включите напоминания','Turn reminders on')]],
 'uz-bulten':[4,0,[T4('Davetiyeyi ve kayıt afişini hazırla','Taklifnoma va roʻyxat afishasini tayyorlang','Подготовьте приглашение и афишу','Prepare the invitation and poster'),T4('Bülteni gönder','Byulletenni yuboring','Отправьте рассылку','Send the newsletter'),T4('Açılma ve kayıt sayılarını izle','Ochilish va roʻyxat sonlarini kuzating','Следите за открытиями и регистрациями','Track opens and sign-ups')]],
 'uz-medya':[5,0,[T4('Kişi izinlerini kontrol et','Shaxs ruxsatlarini tekshiring','Проверьте разрешения на съёмку','Check the photo consents'),T4('Paylaşım takvimini kur','Eʼlonlar taqvimini tuzing','Составьте график публикаций','Set the posting calendar'),T4('Etkinlik günü paylaşımlarını yayınla','Tadbir kuni postlarini eʼlon qiling','Опубликуйте посты в день мероприятия','Publish the event-day posts')]],
 'uz-kiosk':[5,0,[T4('Programları kioska aktar','Dasturlarni kioskka oʻtkazing','Передайте программы в киоск','Publish the programs to the kiosk'),T4('Giriş kartlarını ön baskıya al','Kirish kartalarini oldindan chop eting','Напечатайте бейджи заранее','Pre-print the badges'),T4('Görevli rol ve vardiyalarını dağıt','Xodimlar roli va smenalarini taqsimlang','Распределите роли и смены персонала','Assign staff roles and shifts')]],
 'uz-gun':[5,0,[T4('Kayıt ve karşılamayı aç','Roʻyxat va kutib olishni boshlang','Откройте регистрацию и встречу гостей','Open registration and welcome'),T4('Masa ve saatleri canlı izle','Stol va vaqtlarni jonli kuzating','Следите за столами и временем','Watch tables and times live'),T4('Gelmeyenleri yeniden eşleştir','Kelmaganlarni qayta moslang','Перераспределите неявившихся','Rematch the no-shows')]],
 'uz-acil':[5,0,[T4('Acil numaraları ve hastaneyi teyit et','Favqulodda raqamlar va shifoxonani tasdiqlang','Подтвердите экстренные номера и больницу','Confirm emergency numbers and hospital'),T4('Sorumluyu ata','Masʼulni tayinlang','Назначьте ответственного','Assign the person in charge'),T4('Kioska aktar, SOS düğmesini dene','Kioskka oʻtkazing, SOS tugmasini sinang','Передайте в киоск, проверьте кнопку SOS','Publish to the kiosk, test the SOS button')]],
 'uz-sonuc':[6,1,[T4('Görüşme sonuçlarını 7 günde gir','Uchrashuv natijalarini 7 kunda kiriting','Внесите итоги встреч за 7 дней','Enter meeting results within 7 days'),T4('Anketi gönder','Soʻrovnomani yuboring','Отправьте анкету','Send the survey'),T4('12 aylık takip planını başlat','12 oylik kuzatuv rejasini boshlang','Запустите план контроля на 12 месяцев','Start the 12-month follow-up plan')]],
 'uz-pano':[7,1,[T4('Etkinlik sayılarını gözden geçir','Tadbir koʻrsatkichlarini koʻrib chiqing','Просмотрите показатели мероприятия','Review the event numbers'),T4('Sektör ve kâr kırılımına bak','Tarmoq va foyda taqsimotini koʻring','Посмотрите разбивку по отраслям и прибыли','Check the sector and profit breakdown')]],
 'uz-finans':[7,1,[T4('Tahsilatı kapat','Toʻlovlarni yoping','Закройте оплаты','Close the collections'),T4('Tedarikçi ödemelerini yap','Yetkazib beruvchilarga toʻlang','Оплатите поставщикам','Pay the suppliers'),T4('Hak edişleri hesapla','Mukofotlarni hisoblang','Рассчитайте вознаграждения','Calculate the commissions')]],
 'uz-rapor':[7,0,[T4('Sonuç raporunu oluştur','Natija hisobotini tayyorlang','Сформируйте итоговый отчёт','Build the results report'),T4('Müşteri raporunu kendi dilinde gönder','Mijoz hisobotini oʻz tilida yuboring','Отправьте отчёт заказчику на его языке','Send the client report in their language'),T4('Etkinliği kapat','Tadbirni yoping','Закройте мероприятие','Close the event')]],
};
/* Seçmeli kutucuklar: MODS etkinlik kartındaki modül seçimidir; CMXO buradaki ek seçmeliler (varsayılanı ile) */
const CMXO={'uz-riza':1,'uz-mekan':1,'uz-alan':1,'uz-acil':1,'uz-bulten':0},CMXS={},CMOV={};
let cmPh='',cmMod='',cmRot=null,cmShown=null,cmEvSeen='';
/* simülasyon: etkinlik baştan sona oynar; adım durumu cmSimI'den hesaplanır, kayıt değişmez */
let cmSimOn=false,cmSimI=0,cmSimPlay=false,cmSimSp=1,cmSimT=null,cmSO={},cmSN=0,cmSbHide=false;try{cmSbHide=localStorage.getItem('e360uz-cmsb')==='0'}catch(_){}
const cmEsc=s=>String(s==null?'':s).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
const cmE=()=>{if(!evHas(curEv)&&EV.length)curEv=EV[0].id;return ev(curEv)};
const cmOpt=k=>MODS.includes(k)||k in CMXO;
const cmNeed=(e,k)=>!cmOpt(k)?true:MODS.includes(k)?(e.mods||[]).includes(k):((CMXS[e.id]||{})[k]??!!CMXO[k]);
const cmCanEdit=()=>!cmSimOn&&(isBoss()||ROLE==='sat');
function cmSetNeed(e,k,on){if(MODS.includes(k)){const m=(e.mods||[]).filter(x=>x!==k);if(on)m.push(k);e.mods=MODS.filter(x=>m.includes(x)).concat(m.filter(x=>!MODS.includes(x)))}else{(CMXS[e.id]=CMXS[e.id]||{})[k]=!!on}}
const cmAuto=(e,k,i)=>{const [sg,adv]=CMS_[k];return e.st>sg||(e.st===sg&&i<adv)};
const cmDone=(e,k,i)=>{if(cmSimOn)return cmSO[k]!==undefined&&cmSO[k]+i<cmSimI;const o=CMOV[e.id+'|'+k+'|'+i];return o===undefined?cmAuto(e,k,i):o};
const cmSimSt=seq=>{const m=ST[L].length-1;if(cmSimI>=cmSN)return m;let s=0;seq.forEach(k=>{if(cmSO[k]<cmSimI)s=Math.max(s,CMS_[k][0])});return Math.min(s,m)};
const cmStat=(e,k)=>{const n=CMS_[k][2].length;let d=0;for(let i=0;i<n;i++)if(cmDone(e,k,i))d++;return {n,d,s:d===n?2:d?1:0}};
function cmPhases(){const P=[];let gp='',cur=null;ROUTES.forEach(([k,i,g])=>{if(g)gp=g;if(!gp||!CMS_[k])return;if(!cur||cur.g!==gp){cur={g:gp,mods:[],L:String.fromCharCode(65+P.length)};P.push(cur)}cur.mods.push(k)});return P}
const cmIcon=k=>ICON[k]||(ROUTES.find(z=>z[0]===k)||[])[1]||'gorev';
const cmGi=g=>'cmg'+String(g).replace(/\D/g,'');
const cmSeq=(e,P)=>P.flatMap(p=>p.mods.filter(k=>cmNeed(e,k)));
function cmCur(e,P){for(const k of cmSeq(e,P)){const n=CMS_[k][2].length;for(let i=0;i<n;i++)if(!cmDone(e,k,i))return {k,i}}return null}
const cmPhOf=(P,k)=>(P.find(p=>p.mods.includes(k))||P[0]).g;
const cmPct=n=>L==='tr'?'%'+n:n+'%';
const cmI=(n,x,y,s)=>`<svg class="cmi" x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 24 24">${IK[n]||''}</svg>`;
const cmPol=(r,a)=>{const q=a*Math.PI/180;return [(r*Math.cos(q)).toFixed(2),(r*Math.sin(q)).toFixed(2)]};
const cmArc=(r,a0,a1)=>{const p=cmPol(r,a0),q=cmPol(r,a1);return `M${p[0]} ${p[1]}A${r} ${r} 0 ${a1-a0>180?1:0} 1 ${q[0]} ${q[1]}`};
const cmWrap=s=>{const w=String(s).split(' '),o=[''];w.forEach(x=>{const c=o[o.length-1];if(c&&(c+' '+x).length>13&&o.length<2)o.push(x);else o[o.length-1]=c?c+' '+x:x});return o};

/* Mekân çizimi: her bölge bir kutucuğa bağlıdır; seçilmeyen soluk, biten yeşil */
function cmVenue(e,P){
 const z=(k,inner,bx_,by_)=>{if(!CMS_[k])return '';const nd=cmNeed(e,k),s=cmStat(e,k),lb=t(k)+' · '+(nd?s.d+'/'+s.n+' · '+t('cm_s'+s.s):t('cm_off'));
  return `<g class="cmz ${cmGi(cmPhOf(P,k))} ${nd?'s'+s.s:'off'} ${k===cmMod?'act':''}" data-cmm="${k}" role="button" tabindex="0" aria-label="${cmEsc(lb)}"><title>${cmEsc(lb)}</title>${inner}${nd&&s.s===2?`<circle class="zk" cx="${bx_}" cy="${by_}" r="6.5"/><path class="zkp" d="M${bx_-3} ${by_+.2}l2.1 2.2 3.9-4.4"/>`:''}</g>`};
 const bx=(x,y,w,h,ic)=>`<rect class="zf" x="${x}" y="${y}" width="${w}" height="${h}" rx="6"/>${cmI(ic,x+w/2-7,y+h/2-7,14)}`;
 const zb=(k,x,y,w,h,ic)=>z(k,bx(x,y,w,h,ic),x+w-2,y+2);
 let seats='';for(let r=0;r<3;r++)for(let c=0;c<13;c++)seats+=`<rect class="zs" x="${-63+c*10}" y="${-93+r*10}" width="6" height="5" rx="1.5"/>`;
 let tb='';[-40,-12,16].forEach(y=>[-60,-30,0,30,60].forEach(x=>{tb+=`<circle class="zs" cx="${x}" cy="${y-8.5}" r="2.3"/><circle class="zs z2" cx="${x}" cy="${y+8.5}" r="2.3"/><rect class="zf" x="${x-8}" y="${y-4.5}" width="16" height="9" rx="2.5"/>`}));
 const rt=(x,y)=>`<circle class="zf" cx="${x}" cy="${y}" r="9"/>`+[0,90,180,270].map(a=>{const p=cmPol(13,a+45);return `<circle class="zs" cx="${x+ +p[0]}" cy="${y+ +p[1]}" r="2"/>`}).join('');
 return `<circle class="cm-disc" r="214"/><g clip-path="url(#cmclip)"><g>
  <path class="cm-grid" d="M-220-60H220M-220 0H220M-220 60H220M-120-220V220M-60-220V220M0-220V220M60-220V220M120-220V220"/>
  <rect class="cm-road" x="-230" y="124" width="460" height="38"/><path class="cm-roadl" d="M-230 143H230"/>
  <path class="cm-rail" d="M-230-138H230"/><path class="cm-rail2" d="M-230-138H230"/>
  <rect class="cm-bld" x="-150" y="-124" width="300" height="236" rx="16"/>
  <path class="cm-door" d="M-22 112H22"/><path class="cm-doorl" d="M-22 112a11 11 0 0 1 11-11M22 112a11 11 0 0 0-11-11"/>
  ${z('uz-gezi',`<path class="zf" d="M-33-187l22 6 22-6 22 6v33l-22-6-22 6-22-6z"/><path class="zl" d="M-11-181v33M11-187v33"/><path class="zl zd" d="M-25-159q7-9 14-3"/><path class="zl" d="M0-160c-5-6-7.5-9.500-7.500-13a7.500 7.500 0 0 1 15 0c0 3.500-2.500 7-7.500 13z"/><circle class="zs" cx="0" cy="-173" r="2.300"/><path class="zl zd" d="M13-166q6 4 12-3"/><rect class="zf" x="62" y="-152" width="22" height="11" rx="3"/><rect class="zf" x="87" y="-152" width="22" height="11" rx="3"/><path class="zf" d="M112-152h14a8 8 0 0 1 8 8v3h-22z"/><path class="zl" d="M66-147h14M91-147h14M116-147h10"/>`,31,-181)}
  ${z('uz-lojistik',`<rect class="zf" x="-102" y="-186" width="42" height="38" rx="5"/>${cmI('otel',-89,-175,16)}${rt(181,-17)}${rt(181,17)}<rect class="zf" x="-94" y="132" width="50" height="19" rx="6"/><path class="zl" d="M-88 138h28M-55 138h6"/><circle class="zs" cx="-83" cy="152" r="3.2"/><circle class="zs" cx="-55" cy="152" r="3.2"/>`,-62,-184)}
  ${z('uz-bulten',`<rect class="zf" x="-185" y="-99" width="25" height="18" rx="3"/><path class="zl" d="m-185-96 12.5 9 12.5-9"/>`,-161,-98)}
  ${z('uz-telegram',`<path class="zf" d="M160-88l25-11-7 24-6-8z"/><path class="zl" d="M172-83l13-16"/><path class="zl zd" d="M156-76q-8 6-3 14"/>`,186,-99)}
  ${zb('uz-rehber',-204,-36,42,28,'rehber')}
  ${zb('uz-acil',-204,4,42,28,'acil')}
  ${z('uz-alan',`<rect class="zs" x="-48" y="-121" width="96" height="4" rx="2"/>${seats}<rect class="zs" x="-36" y="97" width="4" height="11" rx="2"/><rect class="zs" x="32" y="97" width="4" height="11" rx="2"/>`,70,-93)}
  ${z('uz-akis',`<rect class="zf" x="-56" y="-114" width="112" height="15" rx="5"/><circle class="zs" cx="-38" cy="-106.5" r="2.6"/><path class="zl" d="M-20-106.5h44"/>`,54,-112)}
  ${z('uz-mekan',bx(-143,-116,54,54,'mekan')+bx(89,-116,54,54,'gorusme'),141,-114)}
  ${z('uz-program',`<rect class="zh" x="-74" y="-56" width="148" height="88" rx="8"/>${tb}`,72,-54)}
  ${zb('uz-sponsor',-143,-52,42,26,'sponsor')}
  ${zb('uz-katalog',-143,-20,42,26,'katalog')}
  ${zb('uz-numune',-143,12,42,26,cmIcon('uz-numune'))}
  ${zb('uz-medya',101,-52,42,26,'medya')}
  ${zb('uz-cagri',101,-20,42,26,'cagri')}
  ${zb('uz-riza',101,12,42,26,'riza')}
  ${zb('uz-finans',-143,48,42,26,cmIcon('uz-finans'))}
  ${zb('uz-sonuc',101,48,42,26,cmIcon('uz-sonuc'))}
  ${zb('uz-gun',-92,62,56,24,cmIcon('uz-gun'))}
  ${zb('uz-kiosk',-17,56,34,36,'kiosk')}
  ${zb('uz-gorev',36,62,56,24,'gorev')}
 </g></g><circle class="cm-rim" r="214"/>`}

function vCember(){
 const e=cmE(),P=cmPhases(),n=P.length;
 if(!evHas(e.id))return head('uz-cember')+`<div class="c"><p class="cs" style="margin:0 0 10px">${t('cm_noev')}</p><button class="btn p" type="button" data-evnew="1">${t('newev')}</button></div>`;
 {let o=0;cmSO={};cmSeq(e,P).forEach(k=>{cmSO[k]=o;o+=CMS_[k][2].length});cmSN=o;if(cmSimI>o)cmSimI=o}
 const cur=cmCur(e,P);
 if(cmEvSeen!==e.id){cmEvSeen=e.id;cmMod=cur?cur.k:P[0].mods[0];cmPh=cmPhOf(P,cmMod)}
 if(!CMS_[cmMod]||!P.some(p=>p.mods.includes(cmMod)))cmMod=cur?cur.k:P[0].mods[0];
 if(!P.some(p=>p.g===cmPh))cmPh=cmPhOf(P,cmMod);
 const ai=P.findIndex(p=>p.g===cmPh),seg=360/n,ph=P[ai];
 /* dönüş: seçili başlık sağa (panelin yanına) gelir; en kısa yoldan döner */
 let tg=-ai*seg;if(cmRot===null){cmRot=tg;cmShown=tg-seg*.6}else{const d=((tg-cmRot)%360+540)%360-180;cmRot+=d}
 const rs=cmShown===null?cmRot:cmShown;
 const tot=P.map(p=>{let a=0,d=0,sel=0;p.mods.forEach(k=>{if(!cmNeed(e,k))return;const s=cmStat(e,k);a+=s.n;d+=s.d;sel++});return {a,d,sel}});
 const A=tot.reduce((x,y)=>x+y.a,0),Dn=tot.reduce((x,y)=>x+y.d,0),pct=A?Math.round(Dn/A*100):0,phd=tot.filter(x=>x.a&&x.a===x.d).length;
 const seq=cmSeq(e,P),si=seq.indexOf(cmMod);
 /* halka */
 let ring='';
 P.forEach((p,pi)=>{const c=pi*seg,sp=seg-9,a0=c-sp/2,ms=p.mods.filter(k=>cmNeed(e,k)),units=ms.reduce((a,k)=>a+CMS_[k][2].length,0)+.7*Math.max(0,ms.length-1),u=units?sp/units:sp;
  ring+=`<g class="${cmGi(p.g)} ${p.g===cmPh?'act':''}"><path class="cm-arc0" d="${cmArc(257,a0,a0+sp)}"/>${tot[pi].d?`<path class="cm-arc1" d="${cmArc(257,a0,a0+sp*tot[pi].d/Math.max(1,tot[pi].a))}"/>`:''}`;
  let pos=0;ms.forEach(k=>{const st=CMS_[k][2],b0=a0+pos*u,b1=a0+(pos+st.length)*u,act=k===cmMod;let firstU=true;
   ring+=`<g class="cm-tk ${act?'act':''}" data-cmm="${k}"><title>${cmEsc(t(k))}</title><path class="cm-hit" d="${cmArc(238,b0,b1)}"/>`;
   st.forEach((_,i)=>{const a=a0+(pos+i+.5)*u,dn=cmDone(e,k,i),isC=cur&&cur.k===k&&cur.i===i,cl=dn?'kd':(isC||(firstU&&i>0))?'kw':'';if(!dn)firstU=false;
    const p1=cmPol(226,a),p2=cmPol(act?250:245,a);ring+=`<path class="kt ${cl} ${isC?'kc':''}" d="M${p1[0]} ${p1[1]}L${p2[0]} ${p2[1]}"/>`;
    if(isC){const q=cmPol(267,a);ring+=`<circle class="cm-pin" cx="${q[0]}" cy="${q[1]}" r="5"/>`}});
   ring+='</g>';pos+=st.length+.7})
  ring+='</g>'});
 /* başlık durakları */
 const stn=P.map((p,pi)=>{const a=pi*seg,fin=((a+cmRot)%360+360)%360,up=Math.sin(fin*Math.PI/180)<-.2,ln=cmWrap(t(p.g)),w=Math.max(58,Math.max(...ln.map(x=>x.length))*7.5+20),h=ln.length*15+24,y0=up?-33-h:33,act=p.g===cmPh,dn=tot[pi].a&&tot[pi].a===tot[pi].d;
  return `<g class="cm-stn ${cmGi(p.g)} ${act?'act':''} ${dn?'dn':''}" data-cma="${a}" data-cmp="${p.g}" role="button" tabindex="0" aria-label="${cmEsc(p.L+' · '+t(p.g)+' · '+tot[pi].d+'/'+tot[pi].a)}" aria-pressed="${act}" style="transform:translate(355px,372px) rotate(${a+rs}deg) translate(306px,0) rotate(${-(a+rs)}deg)">
   <rect class="ht" x="-22" y="${up?-36:20}" width="44" height="16"/><rect class="lb" x="${-w/2}" y="${y0}" width="${w}" height="${h}" rx="9"/>${ln.map((x,i)=>`<text class="l1" x="0" y="${y0+17+i*15}">${cmEsc(x)}</text>`).join('')}<text class="l2" x="0" y="${y0+h-8}">${tot[pi].d}/${tot[pi].a}</text>
   <g class="in"><circle class="bg" r="26"/>${cmI((ROUTES.find(z=>z[0]===p.mods[0])||[])[1]||'gorev',-11,-11,22)}<circle class="bd" cx="19" cy="-19" r="9.5"/><text class="bt" x="19" y="-15.4">${p.L}</text></g></g>`}).join('');
 /* sol: etkinlik kartı */
 const stN=ST[L].length,money=mOK(),stI=cmSimOn?cmSimSt(seq):e.st,org=(SRC[e.src]||SRC.self)[L]+(e.org&&e.org!=='—'?': '+cmEsc(e.org):'');
 const left=`<div class="cm-l">
  <div class="cmc cm-ev"><label class="cm-lb" for="cmEvSel">${t('cm_evc')}</label>
   <select id="cmEvSel" data-cmev="1" style="width:100%" aria-label="${t('cm_evc')}">${EV.map(x=>`<option value="${x.id}" ${x.id===e.id?'selected':''}>${cmEsc(x.n)}</option>`).join('')}</select>
   <div class="cm-ty">${evTy(e)}</div>
   <p class="cm-wh">${evWhen(e)}</p>
   <p class="cm-or" title="${org}">${org}</p>
   <div class="cm-stg" role="img" aria-label="${t('cm_stage')}: ${ST[L][stI]} · ${stI+1}/${stN}">${ST[L].map((x,i)=>`<i class="${i<stI?'is-d':i===stI?'is-n':''}" title="${x}"></i>`).join('')}</div>
   <p class="cm-sn"><b>${ST[L][stI]}</b><span>${t('cm_stage')} ${stI+1}/${stN}</span></p>
   <div class="cm-n3"><div><small>${t('participants')}</small><b>${e.tr}</b></div><div><small>${t('buyers')}</small><b>${e.uz}</b></div><div><small>${t('meets')}</small><b>${e.m}</b></div></div>
   ${money&&e.inc?`<div class="cm-n3 cm-m3"><div><small>${t('income')}</small><b>${fmt(e.inc)}</b></div><div><small>${D.cost.tr==='Gider'?t('cost'):T4('Gider','Xarajat','Расход','Cost')[L]}</small><b>${fmt(cst(e))}</b></div>${isBoss()?`<div><small>${t('profit')}</small><b class="pos">${fmtK(e.inc-cst(e))}</b></div>`:''}</div>`:''}
   <div class="cm-ea"><a class="btn" href="#uz-etkinlik">${ik('etkinlik','ik-16')}${t('cm_open')}</a><button class="btn" type="button" data-evnew="1">${ik('plus','ik-16')}${t('newev')}</button></div>
  </div>
  <div class="cmc cm-pc ${pct===100?'all':''}" title="${cmEsc(t(cmSimOn?'cm_simn':'cm_note'))}"><div class="cm-pr"><b>${cmPct(pct)}</b><span>${pct===100?t('cm_all'):t('cm_ready')}<br>${Dn}/${A} ${t('cm_steps')}</span></div>
   <div class="cm-pb">${P.map((p,pi)=>`<button type="button" class="${cmGi(p.g)} ${p.g===cmPh?'act':''}" data-cmp="${p.g}" title="${cmEsc(p.L+' · '+t(p.g)+' · '+tot[pi].d+'/'+tot[pi].a)}" aria-label="${cmEsc(p.L+' · '+t(p.g)+' · '+tot[pi].d+'/'+tot[pi].a)}"><i style="width:${tot[pi].a?Math.round(tot[pi].d/tot[pi].a*100):0}%"></i></button>`).join('')}</div></div>
  ${cur?`<div class="cmc cm-nx ${cmGi(cmPhOf(P,cur.k))}"><span class="cm-ib">${ik(cmIcon(cur.k),'ik-16')}</span><div class="cm-nxt"><small>${t('cm_now')}</small><b>${cmEsc(CMS_[cur.k][2][cur.i][L])}</b><span>${cmEsc(t(cur.k))}</span></div><button class="cm-go" type="button" data-cmnow="1" aria-label="${t('cm_goto')}" title="${t('cm_goto')}">${ik('arrow','ik-16')}</button></div>`:''}
 </div>`;
 /* sağ: kutucuklar + adımlar */
 const nd=cmNeed(e,cmMod),ms=cmStat(e,cmMod),mi=ph.mods.indexOf(cmMod),can=canR(ROLE,cmMod),ed=cmCanEdit();
 const tiles=ph.mods.map((k,i)=>{const on=cmNeed(e,k),s=cmStat(e,k);
  return `<button type="button" class="cm-t ${on?'on':'off'} ${on&&s.s===2?'dn':''} ${k===cmMod?'act':''}" data-cmm="${k}" data-cmpick="1" aria-pressed="${k===cmMod}" title="${cmEsc(on?t(k):t('cm_add')+': '+t(k))}">
   <span class="cm-tp">${ik(cmIcon(k),'ik-16')}<em>${on?(s.s===2?ik('pck','ik-16'):s.d+'/'+s.n):ik('plus','ik-16')}</em></span>
   <span class="cm-tn">${cmEsc(t(k))}</span>
   <span class="cm-tb"><i style="width:${on?Math.round(s.d/s.n*100):0}%"></i></span></button>`}).join('');
 const steps=CMS_[cmMod][2].map((x,i)=>{const dn=nd&&cmDone(e,cmMod,i),isC=nd&&cur&&cur.k===cmMod&&cur.i===i;
  return `<li class="${dn?'is-d':isC?'is-c':''}"><button type="button" data-cms="${cmMod}|${i}" aria-pressed="${!!dn}" ${nd&&can&&!cmSimOn?'':'disabled'}><span class="cm-ck">${dn?ik('pck','ik-16'):i+1}</span><span class="cm-tx">${cmEsc(x[L])}</span><em>${dn?t('cm_s2'):isC?t('cm_s1'):''}</em></button></li>`}).join('');
 const right=`<div class="cmc cm-r ${cmGi(ph.g)}">
  <div class="cm-rh"><span class="cm-ib">${ik((ROUTES.find(z=>z[0]===ph.mods[0])||[])[1]||'gorev','ik-16')}</span>
   <div class="cm-rt"><small>${t('cm_ph')} ${ph.L} · ${ai+1} / ${n}</small><h2>${t(ph.g)}</h2></div>
   <span class="cm-rc" title="${ph.mods.length} ${t('cm_box')} · ${tot[ai].sel} ${t('cm_sel')}">${tot[ai].d}/${tot[ai].a}</span></div>
  <div class="cm-rbar"><i style="width:${tot[ai].a?Math.round(tot[ai].d/tot[ai].a*100):0}%"></i></div>
  <div class="cm-tiles" title="${cmEsc(t('cm_hint'))}">${tiles}</div>
  <div class="cm-sc ${nd?'':'off'}">
   <div class="cm-sh"><span class="cm-ib">${ik(cmIcon(cmMod),'ik-16')}</span><div><small>${ph.L}${mi+1} · ${t(ph.g)}</small><h3>${cmEsc(t(cmMod))}</h3></div>
    <span class="cm-lt s${nd?ms.s:0}" title="${nd?t('cm_s'+ms.s):t('cm_off')}"><i></i><i></i><i></i></span></div>
   ${nd?'':`<p class="cm-offn">${t('cm_off')}</p>`}
   <ol class="cm-sl">${steps}</ol>
   <div class="cm-sa">${nd?(can?`<a class="btn p" href="#${cmMod}">${ik('arrow','ik-16')}${t('cm_scr')}</a>`:`<a class="btn" href="#${cmMod}">${t('cm_scr')}</a>`):(ed?`<button class="btn p" type="button" data-cmt="${cmMod}">${ik('plus','ik-16')}${t('cm_add')}</button>`:'')}
    ${nd?(cmOpt(cmMod)?(ed?`<button class="btn cm-rm" type="button" data-cmt="${cmMod}">${ik('x','ik-16')}${t('cm_rem')}</button>`:''):`<span class="cm-rq">${ik('lock','ik-16')}${t('cm_req')}</span>`):''}</div>
  </div>
  <div class="cm-nv"><button class="btn" type="button" data-cmgo="-1" ${si<=0?'disabled':''}>${ik('back','ik-16')}${t('cm_prev')}</button><span>${si<0?'–':si+1} / ${seq.length}</span><button class="btn p" type="button" data-cmgo="1" ${si>=seq.length-1?'disabled':''}>${t('cm_next')}${ik('arrow','ik-16')}</button></div>
 </div>`;
 const capT=cmSimOn&&cur&&cur.k===cmMod?CMS_[cur.k][2][cur.i][L]:t(cmMod);
 const cap=`<div class="cm-cap ${cmGi(ph.g)}"><span class="cm-lt s${nd?ms.s:0}"><i></i><i></i><i></i></span><b>${ph.L}${mi+1}</b><span>${cmEsc(capT)}</span></div>`;
 /* simülasyon düğmeleri */
 const sim=`<div class="cm-sim ${cmSimOn?'on':''}" role="group" aria-label="${t('cm_simt')}">${cmSimOn?`<span class="cm-simt"><i></i>${t('cm_simt')}</span>
   <button type="button" class="cm-sb" data-cmsim="toggle" aria-label="${t(cmSimPlay?'cm_pause':'cm_play')}" title="${t(cmSimPlay?'cm_pause':'cm_play')}">${ik(cmSimPlay?'cmpause':'cmplay','ik-16')}</button>
   <button type="button" class="cm-sb" data-cmsim="rst" aria-label="${t('cm_rst')}" title="${t('cm_rst')}">${ik('refresh','ik-16')}</button>
   <div class="cm-sbar" data-cmsimbar="1" role="slider" tabindex="0" aria-label="${t('cm_simt')}" aria-valuemin="0" aria-valuemax="${cmSN}" aria-valuenow="${cmSimI}" title="${cmSimI}/${cmSN}"><i style="width:${cmSN?cmSimI/cmSN*100:0}%"></i></div>
   <span class="cm-sct">${cmSimI}/${cmSN}</span>
   <button type="button" class="cm-sb tx" data-cmsim="spd" aria-label="${t('cm_spd')} ${cmSimSp}×" title="${t('cm_spd')}">${cmSimSp}×</button>
   <button type="button" class="btn" data-cmsim="end">${ik('x','ik-16')}${t('cm_end')}</button>`:`<button type="button" class="btn p" data-cmsim="start" title="${cmEsc(t('cm_simn'))}">${ik('cmplay','ik-16')}${t('cm_sim')}</button>`}</div>`;
 return `<div class="cm ${cmSimOn?'sim':''}">
  <div class="cm-hd"><div class="ph"><div class="bx">${ik('cember')}</div><div><h1>${t('uz-cember')}</h1><p class="cm-sub">${cmSimOn?t('cm_simn'):Dn+'/'+A+' '+t('cm_done')+' · '+phd+'/'+n+' '+t('cm_ph').toLowerCase()}</p></div></div>${sim}</div>
  <div class="cm-g">${left}
   <div class="cm-c"><svg class="cm-svg" viewBox="0 0 710 744" role="group" aria-label="${t('uz-cember')}"><defs><clipPath id="cmclip"><circle r="214"/></clipPath></defs>
    <g class="cm-ring" style="transform:translate(355px,372px) rotate(${rs}deg)">${ring}</g>
    <g transform="translate(355 372)" aria-label="${t('cm_venue')}">${cmVenue(e,P)}</g>
    ${stn}</svg>${cap}</div>
   ${right}</div></div>`}
V['uz-cember']=vCember;

/* çizim sonrası: tam ekran düzen + halkanın dönüşü */
/* sol menü: geniş ekranda yerinde durur (Menü düğmesi gizler/gösterir); dar ekranda çekmece olur */
function cmSb(){const on=CUR==='uz-cember',dr=on&&(innerWidth<1360||cmSbHide),sb=document.getElementById('sb'),mb=document.getElementById('mb');
 document.body.classList.toggle('cm-on',on);document.body.classList.toggle('cm-dr',dr);if(on&&!dr)sb.classList.remove('open');
 if(on)mb.setAttribute('aria-expanded',String(!dr||sb.classList.contains('open')));else mb.removeAttribute('aria-expanded')}
function cmRender(k){const a=document.activeElement,d=a&&a.dataset||{},f0=k||d.cmsim||(d.cmsimbar&&'bar');render();
 if(f0){const f=document.querySelector(f0==='bar'?'[data-cmsimbar]':'[data-cmsim="'+f0+'"]');if(f)try{f.focus({preventScroll:true})}catch(_){}}}
function cmSimClock(){clearInterval(cmSimT);cmSimT=null;if(cmSimOn&&cmSimPlay)cmSimT=setInterval(cmSimTick,700/cmSimSp)}
function cmSimFocus(){const e=cmE(),P=cmPhases(),s=cmSeq(e,P);let k=s.find(m=>cmSO[m]!==undefined&&cmSimI<cmSO[m]+CMS_[m][2].length)||s[s.length-1];if(k){cmMod=k;cmPh=cmPhOf(P,k)}}
function cmSimTick(){if(CUR!=='uz-cember'||!cmSimOn||!cmSimPlay){cmSimPlay=false;cmSimClock();return}
 if(document.querySelector('#ov>*,#lgm:not([hidden]),.dd-b.on'))return; /* açık pencere, dil ya da seçim kutusu varken bekler */
 if(cmSimI<cmSN)cmSimI++;if(cmSimI>=cmSN){cmSimPlay=false;cmSimClock()}cmSimFocus();cmRender()}
function cmSimEnd(){cmSimOn=false;cmSimPlay=false;cmSimClock();cmEvSeen=''}
function cmAfter(){const on=CUR==='uz-cember';cmSb();if(!on){if(cmSimOn)cmSimEnd();cmShown=null;if(cmRot!==null)cmShown=cmRot;return}
 if(cmShown===cmRot)return;const tg=cmRot;cmShown=tg;
 const go=()=>{const r=document.querySelector('.cm-ring');if(!r)return;r.style.transform=`translate(355px,372px) rotate(${tg}deg)`;
  document.querySelectorAll('.cm-stn').forEach(s=>{const a=+s.dataset.cma;s.style.transform=`translate(355px,372px) rotate(${a+tg}deg) translate(306px,0) rotate(${-(a+tg)}deg)`})};
 requestAnimationFrame(()=>requestAnimationFrame(go))}
render=(o=>function(){o.apply(this,arguments);try{cmAfter()}catch(x){console.error('[event360 UZ] cember',x)}})(render);

function cmAct(el){
 const d=el.dataset,e=cmE(),P=cmPhases();
 if(d.cmsim){const a=d.cmsim;
  if(a==='start'){cmSimOn=true;cmSimI=0;cmSimPlay=true}
  else if(a==='toggle'){if(cmSimI>=cmSN)cmSimI=0;cmSimPlay=!cmSimPlay}
  else if(a==='rst'){cmSimI=0;cmSimPlay=true}
  else if(a==='spd'){cmSimSp=cmSimSp===1?2:cmSimSp===2?4:1}
  else if(a==='end'){cmSimEnd()}
  cmSimClock();if(cmSimOn)cmSimFocus();cmRender(a==='start'?'toggle':a==='end'?'start':a);return}
 if(d.cmp){cmPh=d.cmp;const p=P.find(x=>x.g===cmPh),c=cmCur(e,P);cmMod=(c&&p.mods.includes(c.k)?c.k:p.mods.find(k=>cmNeed(e,k)&&cmStat(e,k).s<2)||p.mods.find(k=>cmNeed(e,k))||p.mods[0])}
 else if(d.cmm){const k=d.cmm;cmMod=k;cmPh=cmPhOf(P,k);
  if(d.cmpick&&!cmNeed(e,k)&&cmCanEdit()){cmSetNeed(e,k,true);toast(t(k)+' '+t('cm_added'),()=>{cmSetNeed(e,k,false);render()})}}
 else if(d.cmt){const k=d.cmt,on=!cmNeed(e,k);if(!cmCanEdit()||!cmOpt(k))return;cmSetNeed(e,k,on);toast(t(k)+' '+t(on?'cm_added':'cm_removed'),()=>{cmSetNeed(e,k,!on);render()})}
 else if(d.cms){const [k,i]=d.cms.split('|');if(!cmNeed(e,k)||!canR(ROLE,k))return;CMOV[e.id+'|'+k+'|'+i]=!cmDone(e,k,+i)}
 else if(d.cmgo){const s=cmSeq(e,P),i=s.indexOf(cmMod),j=i<0?0:Math.max(0,Math.min(s.length-1,i+ +d.cmgo));if(s[j]){cmMod=s[j];cmPh=cmPhOf(P,cmMod)}}
 else if(d.cmnow){const c=cmCur(e,P);if(c){cmMod=c.k;cmPh=cmPhOf(P,c.k)}}
 else return;
 const key=['cmp','cmm','cmt','cms','cmgo','cmnow'].find(x=>d[x]!==undefined),val=d[key],inR=!!el.closest('.cm-r'),inS=!!el.closest('.cm-svg');
 render();
 const c=[...document.querySelectorAll(`[data-${key}="${CSS.escape(val)}"]`)],f=c.find(x=>!!x.closest('.cm-r')===inR&&!!x.closest('.cm-svg')===inS&&!x.disabled)||c.find(x=>!x.disabled);if(f)try{f.focus({preventScroll:true})}catch(_){}}
const cmSel='[data-cmp],[data-cmm],[data-cmt],[data-cms],[data-cmgo],[data-cmnow],[data-cmsim]';
document.addEventListener('click',ev_=>{if(CUR!=='uz-cember'||!ev_.target.closest)return;
 if(ev_.target.closest('#mb')&&innerWidth>=1360){ev_.stopPropagation();ev_.preventDefault();cmSbHide=!cmSbHide;try{localStorage.setItem('e360uz-cmsb',cmSbHide?'0':'1')}catch(_){}cmSb();return}
 const br=ev_.target.closest('[data-cmsimbar]');if(br&&cmSimOn){const r=br.getBoundingClientRect();cmSimI=Math.max(0,Math.min(cmSN,Math.round((ev_.clientX-r.left)/r.width*cmSN)));cmSimFocus();cmRender('bar');return}
 const el=ev_.target.closest(cmSel);
 if(el&&el.closest('#pg')){if(el.disabled)return;ev_.stopPropagation();cmAct(el);return}
 const sb=document.getElementById('sb');if(sb.classList.contains('open')&&!ev_.target.closest('#sb,#mb'))sb.classList.remove('open')},true);
document.addEventListener('keydown',ev_=>{if(CUR!=='uz-cember')return;
 if(cmSimOn&&ev_.target.dataset&&ev_.target.dataset.cmsimbar){const st={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1}[ev_.key],v=ev_.key==='Home'?0:ev_.key==='End'?cmSN:st?cmSimI+st:null;if(v===null)return;ev_.preventDefault();cmSimI=Math.max(0,Math.min(cmSN,v));cmSimPlay=false;cmSimClock();cmSimFocus();cmRender('bar');return}
 if(ev_.key!=='Enter'&&ev_.key!==' ')return;const el=ev_.target;if(!el.matches||!el.matches('g[data-cmp],g[data-cmm]'))return;ev_.preventDefault();cmAct(el)});
document.addEventListener('change',ev_=>{const el=ev_.target;if(!el.dataset||!el.dataset.cmev)return;ev_.stopPropagation();if(evHas(el.value)){if(cmSimOn)cmSimEnd();curEv=el.value;render()}},true);
addEventListener('resize',()=>{if(CUR==='uz-cember')cmSb()});
/* ? düğmesi: bu ekranın kısa kullanımı */
const CMH=[T4('Soldaki karttan etkinliği seçin.','Chapdagi kartadan tadbirni tanlang.','Выберите мероприятие в карточке слева.','Pick the event in the card on the left.'),
 T4('Çemberde bir başlığa tıklayın: halka döner, kutucukları sağda açılır.','Doirada boʻlimni bosing: halqa aylanadi, qutilari oʻngda ochiladi.','Нажмите раздел на круге: кольцо повернётся, блоки откроются справа.','Click a section on the wheel: the ring turns and its boxes open on the right.'),
 T4('Sağdaki kutucuklardan etkinliğe gerekenleri seçin, gerekmeyeni çıkarın.','Oʻngdagi qutilardan keraklilarni tanlang, keraksizini chiqaring.','Справа выберите нужные блоки и уберите лишние.','On the right pick the boxes the event needs and remove the rest.'),
 T4('Adımları sırayla işaretleyin: mekân ve yüzde buna göre dolar.','Qadamlarni ketma-ket belgilang: maydon va foiz shunga qarab toʻladi.','Отмечайте шаги по порядку: площадка и процент заполняются.','Tick the steps in order: the venue and the percentage fill up.'),
 T4('Simülasyonu başlat düğmesi etkinliği baştan sona oynatır. Kayıtlar değişmez.','Simulyatsiyani boshlash tugmasi tadbirni boshidan oxirigacha oʻynatadi. Yozuvlar oʻzgarmaydi.','Кнопка «Запустить симуляцию» проигрывает мероприятие от начала до конца. Записи не меняются.','Start simulation plays the event from start to finish. Records do not change.')];
hlpOpen=(o=>function(r){o(r);if(r!=='uz-cember')return;const p=document.querySelector('#ov .doc p.cs');if(p)p.outerHTML='<ol class="hst">'+CMH.map(x=>'<li>'+x[L]+'</li>').join('')+'</ol>'})(hlpOpen);
