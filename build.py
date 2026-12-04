import html,json,re
E=html.escape
A=json.load(open('/home/phamvanphuc/tnp/demo_ads/assets/arts.json'))
POS=[]
def ad(zone,name,size,cls,env='desktop',extra=''):
    id=f'zone-{zone}'
    POS.append((env,id,name,size))
    vis='hide_mb' if env=='desktop' else 'hide_pc'
    return f'<div class="ad {cls} displayads zone-{env} {vis}" id="{id}" name="{E(name)}" {extra}><div><b>{E(name)}</b><span>Zone {zone} · {size}</span></div></div>'
def pr(id,name,typ,inner,cls='',size='Tin bài PR / tài trợ'):
    POS.append(('pr',id,name,typ))
    return f'<div class="pr {typ} {cls}" id="{id}" name="{E(name)}">{inner}</div>'
def th(i): return f'<div class="thumb"><img loading="lazy" src="{A[i]["img"]}" alt=""></div>'
def mad(id,name,size,cls):
    POS.append(('mobile',id,name,size))
    return f'<div class="ad {cls} displayads zone-mobile hide_pc" id="{id}" name="{E(name)}"><div><b>{E(name)}</b><span>{size}</span></div></div>'
def art(i,cls='',d=False,meta=''):
    t=E(A[i]['t']); m=f'<div class="meta">{E(meta)}</div>' if meta else ''
    p='<p>'+t[:0]+'Tóm tắt nội dung bài viết hiển thị tại đây, giúp người đọc nắm nhanh thông tin chính.</p>' if d else ''
    if 'row' in cls: return f'<a class="art {cls}" href="#">{th(i)}<div><h3>{t}</h3>{m}{p}</div></a>'
    return f'<a class="art {cls}" href="#">{th(i)}<h3>{t}</h3>{p}{m}</a>'
def sec(title,subs,body,attrs=''):
    s=''.join(f'<a href="#">{E(x)}</a>' for x in subs)
    return f'<section class="card" {attrs}><div class="sec-h"><h2>{E(title)}</h2><div class="subs">{s}</div></div>{body}</section>'
def cat(title,subs,ids):
    return sec(title,subs,'<div class="cat-grid">'+art(ids[0],'',True,'Hôm nay')+'<div class="list">'+''.join(art(i,'row',False,'2 giờ trước') for i in ids[1:5])+'</div></div>')

# ---- hero
hero=f'''<div class="m-date">🕘 Thứ Ba, ngày 01/12/2026, 10:59 (GMT+7)</div><section class="dv-hero"><div class="hl-main tinbaipr tieudiem-moinong" id="tieudiem1" name="Tiêu điểm 1"><a href="#"><h2>{E(A[1]["t"])}</h2>{th(1)}<span class="cl">Kinh tế</span><p class="m-only">Thủ tướng yêu cầu tổ chức tín dụng giảm mặt bằng lãi suất cho vay đối với lĩnh vực sản xuất, kinh doanh.</p></a></div>
<ul class="hl-list tinbaipr tieudiem-moinong" id="tieudiem2-6" name="Tiêu điểm 2-6">{''.join(f'<li><a href="#"><b>{E(A[i]["t"])}</b><span class="m-row">{th(i)}<span class="cl">{c}</span><em>Tóm tắt nội dung bài viết hiển thị tại đây, giúp người đọc nắm nhanh thông tin chính của bài.</em></span></a></li>' for i,c in ((2,'Xã hội'),(0,'Thời sự'),(3,'Thời sự'),(4,'Pháp luật'),(5,'Thế giới')))}</ul></section>
<div class="three tinbaipr tieudiem-moinong" id="tieudiem7-9" name="Tiêu điểm 7-9">{''.join(art(i) for i in (6,7,8))}</div>
<div class="ticker"><b>⚡</b>{''.join(f'<a href="#">{E(t)}</a>' for t in ['Mối họa ốc sên châu Phi','Thủ tướng Chính phủ đối thoại với nông dân năm 2026','Bầu cử trưởng thôn nhiệm kỳ 2026 - 2031','Kỳ họp thứ 2, Quốc hội khóa XVI'])}</div>
<div class="sponsor-banner boxtaitro" id="boxphiasau" name="Box tài trợ chuyên mục (Phía sau)"><div><small>Chuyên mục tài trợ</small><b>PHÍA SAU</b></div></div>
<section class="stream">{''.join(art(i,'row big-row',True,c) for i,c in [(9,'Bạn đọc'),(14,'Xã hội'),(34,'Thể thao'),(30,'Nhà đất'),(13,'Thế giới'),(46,'Kinh tế')])}</section>'''
for a,n in [('tieudiem1','Tiêu điểm 1'),('tieudiem2-6','Tiêu điểm 2-6'),('tieudiem7-9','Tiêu điểm 7-9')]: POS.append(('pr',a,n,'tinbaipr'))
POS.append(('pr','boxphiasau','Box tài trợ chuyên mục (Phía sau)','boxtaitro'))

events=''.join(f'<a class="art" href="#">{th(i).replace("class=\"thumb\"","class=\"thumb\" style=\"border-radius:0;aspect-ratio:16/9\"")}<div><h3>{E(A[i]["t"])}</h3></div></a>' for i in (19,20,21))
ev=f'<section class="card boxtaitro" id="boxsukiennong" name="Box sự kiện (box-event-home-large)"><div class="sec-h"><h2>Sự kiện</h2><div class="subs"><a href="#">Tự hào Nông dân Việt Nam</a><a href="#">Lắng nghe nông dân nói</a></div></div><div class="event">{events}</div></section>'
POS.append(('pr','boxsukiennong','Box sự kiện (box-event-home-large)','boxtaitro'))

hoi=sec('Hội và Cuộc sống',['Tin hoạt động hội','Lắng nghe nông dân','Chân dung cán bộ Hội'],'<div class="cat-grid">'+art(27,'',True,'Hôm nay')+'<div class="list">'+''.join(art(i,'row') for i in (24,25,26,52))+'</div></div>')
thoisu=cat('Thời sự',['Chính trị','Nóng 24/7','Hồ sơ - Tư liệu'],[28,35,44,15,43])
thegioi=cat('Thế giới',['Cộng đồng Việt','Điểm nóng','Góc chuyên gia'],[37,39,42,10,13])
kinhte=cat('Kinh tế',['Đầu tư - Tài chính','Thị trường','Năng lượng mới'],[14,46,33,22,50])
thethao=cat('Thể thao',['Bóng đá','Chuyển nhượng','U17 World Cup'],[34,51,8,58,12])
nhanong=cat('Nhà nông',['Tin nông nghiệp','Muôn cách làm giàu','Nông thôn mới'],[7,45,53,60,61])
nongthon=sec('Nông thôn mới · Giảm nghèo',['Môi trường xanh','Khuyến nông'],'<div class="cols-3">'+''.join(art(i,'',False,'Hôm qua') for i in (81,68,40))+'</div>')
phapluat=cat('Pháp luật',['Pháp đình','An ninh trật tự','Hồ sơ vụ án'],[73,74,4,41,47])
vanhoa=cat('Văn hóa - Giải trí',['Chuyện của Sao','Phim ảnh','Âm nhạc'],[6,18,75,63,16])
bandoc=cat('Bạn đọc',['Ý kiến bạn đọc','Đường dây nóng','Nhân ái'],[76,9,64,56,23])
nhadat=sec('Nhà đất',['Chính sách','Thị trường'],'<div class="cols-4">'+''.join(art(i) for i in (30,31,32,67))+'</div>')
multi='<section class="multi boxvideo" id="boxmultimedia" name="Multimedia"><div class="sec-h"><h2>Multimedia</h2><div class="subs" style="color:#9aa3b2"><a href="#">Clip</a><a href="#">Ảnh</a><a href="#">Infographic</a><a href="#">Emagazine</a></div></div><div class="cols-4">'+''.join(art(i,'',False,'Video · 02:14') for i in (69,70,71,72))+'</div></section>'
POS.append(('pr','boxmultimedia','Multimedia','boxvideo'))
gdkc=sec('Gia đình · Đông Tây - Kim Cổ',[],'<div class="cols-2"><div class="list">'+''.join(art(i,'row') for i in (49,29,54))+'</div><div class="list">'+''.join(art(i,'row') for i in (66,17,48))+'</div></div>')

# mobile-only sandwiches
m_top=mad('m-top','Top Banner','640 x 320','m-top'); m_c1=mad('m-center-1','Center Banner 1','300 x 250','m-center'); m_med=mad('m-medium','Medium Banner','300 x 250','m-center')
m37=m38=m39=m40=''
m39=ad(39,'Mobile Giữa trang','300 x 250','mrec','mobile'); m40=ad(40,'Mobile Cuối trang','300 x 250','mrec','mobile')


rank='<div class="widget"><h4>Đọc nhiều</h4><ol class="rank">'+''.join(f'<li>{E(A[i]["t"])}</li>' for i in (9,14,46,44,0))+'</ol></div>'
latest='<div class="widget"><h4>Tin mới nhất</h4><div class="list">'+''.join(art(i,'row') for i in (11,12,55,79,80))+'</div></div>'
gold='<div class="widget taitrochuyenmuc" id="boxgiavang" name="Box giá vàng - ngoại tệ"><h4>Giá vàng - Ngoại tệ</h4><table class="tbl"><tr><td>SJC Mua</td><td>156.20</td></tr><tr><td>SJC Bán</td><td>158.20</td></tr><tr><td>USD/VND</td><td>26.340</td></tr><tr><td>EUR/VND</td><td>30.720</td></tr></table></div>'
POS.append(('pr','boxgiavang','Box giá vàng - ngoại tệ','taitrochuyenmuc'))
def dvbox(title,i,sapo='',bullet='',cls=''):
    p=f'<p>{E(sapo)}</p>' if sapo else ''
    b=f'<ul class="bul"><li><a href="#">{E(bullet)}</a></li></ul>' if bullet else ''
    return f'<div class="dv-box {cls}"><h4>{E(title)}</h4><a href="#">{th(i)}<h3>{E(A[i]["t"])}</h3>{p}</a>{b}</div>'
SAPO='Tóm tắt nội dung bài viết hiển thị tại đây, giúp người đọc nắm nhanh thông tin chính của bài.'
def rows(lst): return ''.join(art(i,'row big-row',True,c) for i,c in lst)
def tl(i): return E(A[i]['t'])

side_promo=pr('boxsukien-sidebar','Box banner sự kiện (sidebar)','boxtaitro','<small>Sự kiện</small><b>HỘI NGHỊ THỦ TƯỚNG CHÍNH PHỦ ĐỐI THOẠI VỚI NÔNG DÂN NĂM 2026</b>')
luutru_items=''.join(f'<a href="#">{th(i)}<h3>{tl(i)}</h3></a>' for i in (20,21))
luutru=f'<div class="dv-box boxtaitro luutru" id="boxsukiennong" name="Box sự kiện (box-event-home-large)"><h4>Lưu trữ truyền thông</h4>{luutru_items}</div>'
tt=pr('boxtaitronoidung','Box tài trợ nội dung','boxtaitro','<small>Giải báo chí toàn quốc</small>'+th(19)+'<b>'+tl(19)+'</b>')
side1=('<div class="side-date">Thứ Ba, ngày 01/12/2026</div>'+side_promo+dvbox('Kính đa tròng',17)
  +dvbox('Dân Việt trò chuyện',18,'Hồ Ngọc Hà hẹn gặp chúng tôi trong khuôn viên một khách sạn sang trọng, nằm giữa lòng Hà Nội.')
  +luutru+tt+dvbox('Khoa học Công nghệ',22,SAPO,A[33]['t'])+ad(94,'Banner cuối cột phải','300 x 250','mrec'))

dd_inner=(f'<div class="dd-tag">Đại đoàn kết dân tộc</div><div class="dd-grid"><div><h3>{tl(23)}</h3><p>{SAPO}</p></div>{th(23)}'
  +'<ul class="dot">'+''.join(f'<li><a href="#">{tl(i)}</a></li>' for i in (57,66))+'</ul></div>')
blockA=pr('boxdaidoanket','Box chuyên mục Đại đoàn kết dân tộc','boxtaitro',dd_inner,'dd-block')

hv2=''.join(f'<a href="#">{th(i)}<h4>{tl(i)}</h4></a>' for i in (25,26))
blockB=(f'<section class="hvcs boxtaitro" id="boxhvcs" name="Khối Hội và Cuộc sống"><div class="hvcs-h"><h2>Hội Và Cuộc Sống</h2>'
 '<span>/ Tin hoạt động hội / Lắng nghe Nông dân / Đời sống Nông thôn / Chân dung cán bộ Hội / Kinh tế tập thể</span></div>'
 f'<div class="hvcs-b"><a class="hv1" href="#"><h3>{tl(24)}</h3>{th(24)}<p>{SAPO}</p></a><div class="hv2">{hv2}</div>'
 f'<div class="hv3"><div class="hv3-h">HOẠT ĐỘNG CỦA THƯỜNG TRỰC TRUNG ƯƠNG HỘI NÔNG DÂN VIỆT NAM</div>'
 f'<div class="hv3-p">{th(27)}<div><b>ĐỒNG CHÍ LƯƠNG QUỐC ĐOÀN</b><span>Ủy viên BCH Trung ương Đảng, Chủ tịch BCH Trung ương Hội Nông dân Việt Nam.</span></div></div>'
 f'<a href="#">{th(52)}<h4>{tl(52)}</h4></a></div></div></section>')
POS.append(('pr','boxhvcs','Khối Hội và Cuộc sống','boxtaitro'))

hero_m=hero.replace('<ul class="hl-list',m_c1+'<ul class="hl-list',1)
row1=f'<div class="two"><div class="stack">{m_top}{hero_m}</div><aside class="col-ads">{side1}</aside></div>'
nhadat_b=(f'<section class="nhadat"><h2>Nhà đất</h2><a class="nd-lead" href="#">{th(31)}<div><h3>{tl(31)}</h3><p>{SAPO}</p></div></a>'
  '<div class="three-s">'+''.join(art(i) for i in (30,32,67))+'</div></section>')
docnhieu=(f'<section class="docnhieu"><h2>☆ Tin đọc nhiều</h2><a class="nd-lead" href="#">{th(38)}<div><h3>{tl(38)}</h3><p>{SAPO}</p></div></a>'
  '<div class="four">'+''.join(art(i) for i in (39,40,41,42))+'</div></section>')
main2=(rows([(7,'Nhà nông'),(45,'Nhà nông'),(14,'Kinh tế')])+nhadat_b+'<div class="m2b">'+m39
  +rows([(80,'Chuyển động Sài Gòn'),(79,'Thời sự'),(4,'Pháp luật')])+docnhieu
  +rows([(43,'Thế giới'),(12,'Thời sự'),(55,'Thời sự'),(73,'Pháp luật'),(47,'Video'),(16,'Gia đình'),(28,'Thời sự'),(29,'Xã hội')])
  +m_med+'<div class="more"><button class="btn-g">Xem thêm</button></div></div>')
side2=(ad(68,'Banner đầu cột phải','300 x 250','mrec')+dvbox('Nông dân với An toàn thực phẩm',52,SAPO,A[24]['t'],'tint')
  +ad(84,'Banner giữa cột phải','300 x 250','mrec')+dvbox('Môi trường xanh',53,SAPO,A[41]['t'],'tint')
  +dvbox('Chuyển đổi số nông nghiệp',54,SAPO,A[33]['t'],'tint')+ad(32,'Banner cột phải 3','300 x 250','mrec')
  +dvbox('Giảm nghèo nông thôn',55,SAPO,A[81]['t'])+dvbox('Hồ sơ - Tư liệu',56,SAPO,'','dark')
  +dvbox('Nông thôn mới',57,SAPO,A[38]['t'])+dvbox('Báo Nông thôn Ngày nay',58)+gold)
def c3(title,ids,bul):
    L=A
    return (f'<div class="c3"><div class="c3-h"><h3>{E(title)}</h3><span>···</span></div><a class="c3-lead" href="#">{th(ids[0])}<b>{E(L[ids[0]]["t"])}</b><p>{SAPO}</p></a>'
            '<ul class="bul">'+''.join(f'<li><a href="#">{E(L[i]["t"])}</a></li>' for i in ids[1:3])+'</ul>'
            '<div class="c3-two">'+''.join(f'<a href="#">{th(i)}<h4>{E(L[i]["t"])}</h4></a>' for i in ids[1:3])+'</div><div class="c3-more">Xem thêm →</div></div>')
def c3s(title,cls,pre,ids):
    sfx=' · desktop' if pre=='tc-d' else ' · mobile'
    for nm,idn in (('TOP 1 TRANG CHỦ',pre+'-top1'),('TOP 2 TRANG CHỦ',pre+'-top2-1'),('TOP 2 TRANG CHỦ',pre+'-top2-2')):
        POS.append(('pr',idn,nm+sfx,'top-trangchu'))
    lead=f'<div class="tp tinbaipr top-trangchu" id="{pre}-top1" name="TOP 1 TRANG CHỦ"><a class="c3-lead" href="#">{th(ids[0])}<b>{E(A[ids[0]]["t"])}</b><p>{SAPO}</p></a></div>'
    two=''.join(f'<li><div class="tp tinbaipr top-trangchu" id="{pre}-top2-{k}" name="TOP 2 TRANG CHỦ"><a href="#">{E(A[i]["t"])}</a></div></li>' for k,i in enumerate(ids[1:3],1))
    return f'<div class="c3 {cls}"><div class="c3-h"><h3>{E(title)}</h3><span>···</span></div>{lead}<ul class="bul">{two}</ul></div>'
cat3=('<section class="cat3">'+c3s('Radio Nông dân','c3-m','tc-m',[24,25,26])
  +c3('Nhà nông',[7,45,53],0)+c3('Muôn cách làm giàu',[60,69,70],0)+c3('Kinh tế nông nghiệp',[61,71,72],0)
  +c3s('Tin tức','c3-d','tc-d',[28,35,44])+c3('Kinh tế',[14,46,33],0)+c3('Xã hội',[2,44,29],0)
  +c3('Thế giới',[37,39,42],0)+c3('Chính trị',[0,1,15],0)+c3('Thể thao',[34,51,8],0)
  +c3('Đông Tây - Kim Cổ',[66,17,48],0)+c3('Chuyển động Sài Gòn',[80,79,67],0)+c3('Giảm nghèo nông thôn',[55,81,57],0)
  +'</section>')
home_body=row1+blockA+blockB+multi+f'<div class="two"><div class="stack">{main2}</div><aside class="col-ads">{side2}</aside></div>'+cat3+m40


z29=ad(29,'Masthead đầu trang','970 x 250','masthead')
z87=ad(87,'Banner dưới menu 1','970 x 90','center')
z35=ad(35,'Banner dưới menu 2','970 x 90','center')
z86=ad(86,'Banner trước footer','970 x 90','center')
POS.append(('desktop','left-image','Banner dính trái (ads-col-left, màn ≥1500px)','120 x 600'))
POS.append(('desktop','right-image','Banner dính phải (right-image, màn ≥1500px)','120 x 600'))
leftimg='<div class="ad displayads zone-desktop hide_mb left-image side-skin" id="left-image" name="Banner dính trái"><div><b>Banner dính trái</b><span>left-image · 120 x 600</span></div></div>'
rightimg='<div class="ad displayads zone-desktop hide_mb right-image" id="right-image" name="Banner dính phải (right-image)"><div><b>Banner dính phải</b><span>right-image · 120 x 600</span></div></div>'
POPUP_POS=('desktop','popup','Popup quảng cáo (hiện sau 3 giây)','500 x 500'); POS.append(POPUP_POS)

grp={}
for env,i,n,s in POS: grp.setdefault(env,[]).append((i,n,s))
menu='<a href="index.html">Toàn bộ trang chủ</a>'
menu+='<h4>Display ads · Desktop</h4><a href="?type=zone-desktop">Tất cả vị trí desktop</a>'+''.join(f'<a href="#{i}">{E(n)}<small>{E(s)}</small></a>' for i,n,s in grp['desktop'])
menu+='<h4>Display ads · Mobile</h4><a href="?type=zone-mobile">Tất cả vị trí mobile</a>'+''.join(f'<a href="#{i}">{E(n)}<small>{E(s)}</small></a>' for i,n,s in grp['mobile'])
menu+='<h4>Tin bài PR · Box tài trợ</h4>'+''.join(f'<a href="?type={t}">Nhóm: {t}</a>' for t in ['tinbaipr','top-trangchu','top-chuyenmuc','top-tieumuc','boxtaitro','taitrochuyenmuc','boxvideo'])
menu+=''.join(f'<a href="#{i}">{E(n)}<small>{E(s)}</small></a>' for i,n,s in grp['pr'])
menu+='<h4>Chuyên mục</h4>'

MENU=['Trang chủ','Thời sự','Thế giới','Nhà nông','Hội và Cuộc sống','Kinh tế','Nhà đất','Thể thao','Pháp luật','Văn hóa - Giải trí','Xã hội','Bạn đọc','Media','Chuyển động Sài Gòn','Gia đình','Công nghệ']
SL={k:'chuyen-muc.html' for k in ['Thời sự','Thế giới','Nhà nông','Hội và Cuộc sống','Kinh tế','Nhà đất','Thể thao','Pháp luật','Văn hóa - Giải trí','Xã hội','Bạn đọc','Media','Chuyển động Sài Gòn','Gia đình','Công nghệ']}
nav=''.join(f'<li class="{"on home" if m=="Trang chủ" else ""}"><a href="{"index.html" if m=="Trang chủ" else SL.get(m,"#")}">{E(m)}</a></li>' for m in MENU)
hot=''.join(f'<a href="#">{E(t)}</a>' for t in ['Ốc sên châu Phi','Đối thoại Thủ tướng 2026','Kỳ họp Quốc hội','Bão số 4','Bầu cử trưởng thôn'])
menu=menu.replace('<h4>Chuyên mục</h4>','')

popup='''<div class="popup" id="popup" name="Popup quảng cáo" role="dialog" aria-modal="true" hidden>
 <div class="popup-box displayads zone-desktop" id="popup-box"><button class="popup-x" aria-label="Đóng" onclick="closePopup()">×</button>
  <div class="popup-in"><span class="tag">QC</span><b>Popup quảng cáo</b><span>500 x 500 · hiện sau 3 giây khi vào trang</span><button class="cta" type="button">Tìm hiểu thêm</button></div></div></div>'''

page=f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Demo vị trí quảng cáo trang chủ Dân Việt</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/demo.css">
</head><body class="pg-home">
<div class="demo-bar"><div class="wrap">
 <button onclick="toggleMenu()">☰ Vị trí quảng cáo</button>
 <span class="tit">Demo ads · Dân Việt<small>Trang chủ</small></span>
 <button onclick="openPopup()">Xem popup</button>
 <button id="grayBtn" onclick="toggleGray()">Chế độ xám</button>
 <div class="tabs"><a class="on" href="index.html">Desktop</a><a href="mobile.html">Mobile</a></div>
</div></div>
<aside id="leftMenu">{menu}</aside><div class="scrim" onclick="toggleMenu(false)"></div>
<div class="site">
{z29}
<header class="dv-head"><div class="wrap dv-top">
 <button class="m-burger" aria-label="Menu" onclick="document.documentElement.classList.toggle('navopen')">☰</button><a class="dv-logo" href="index.html"><svg viewBox="0 0 40 34" width="38" height="32" aria-hidden="true"><path d="M20 2 3 17h5v15h24V17h5z" fill="#0a7d3b"/><path d="M15 32V20h10v12" fill="#fff"/></svg><span>DÂN VIỆT<small>Sát cánh cùng nông dân Việt</small></span></a>
 <nav class="dv-links"><a href="#"><i style="background:#8cc63f"></i>Etime</a><a href="#"><i style="background:#2ea44f"></i>Trang trại Việt</a><a href="#"><i style="background:#e5484d"></i>Thế giới tiếp thị</a><a href="#"><i style="background:#2f9e5b"></i>Dân Việt Media</a><a href="#"><i style="background:#e11d2e"></i>Nông thôn mới</a></nav>
 <form class="search"><input placeholder="Tìm kiếm"><button type="button" aria-label="Tìm">🔍</button></form><a class="login" href="#">⊙ Đăng nhập</a><span class="m-icons"><i>🔍</i><i>⊙</i></span></div></header>
<nav class="mainnav"><div class="wrap"><ul>{nav}</ul><span class="burger">☰</span></div></nav>
<main><div class="wrap stack">
 {z87}{z35}
 {home_body}
 {z86}
</div></main>
<footer><div class="wrap">
<div class="f-top"><a class="f-logo" href="index.html"><svg viewBox="0 0 40 34" width="38" height="32" aria-hidden="true"><path d="M20 2 3 17h5v15h24V17h5z" fill="#0a7d3b"/><path d="M15 32V20h10v12" fill="#fff"/></svg><span>DÂN VIỆT<small>Sát cánh cùng nông dân Việt</small></span></a>
<div class="f-btns"><a href="#">TÒA SOẠN</a><a href="#">ĐẶT BÁO</a><a href="#">QUẢNG CÁO</a></div></div>
<div class="f-menu"><div class="fm"><a class="fm-h" href="chuyen-muc.html">Thời sự</a><a href="chuyen-muc.html">Kính đa tròng</a><a href="chuyen-muc.html">Chính trị</a><a href="chuyen-muc.html">Nóng 24/7</a><a href="chuyen-muc.html">Hồ sơ - Tư liệu</a><a href="chuyen-muc.html">Bảo vệ nền tảng tư tưởng của Đảng</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Thế giới</a><a href="chuyen-muc.html">Cộng đồng Việt</a><a href="chuyen-muc.html">Điểm nóng</a><a href="chuyen-muc.html">Góc chuyên gia</a><a href="chuyen-muc.html">Vũ khí - Quân sự</a><a href="chuyen-muc.html">Hồ sơ người nổi tiếng</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Nhà nông</a><a href="chuyen-muc.html">Tin nông nghiệp</a><a href="chuyen-muc.html">Muôn cách làm giàu</a><a href="chuyen-muc.html">Giải báo chí nông nghiệp - nông dân - nông thôn</a><a href="chuyen-muc.html">Ngon - Sạch - Lạ</a><a href="chuyen-muc.html">Thực phẩm xanh - Sống an lành</a><a href="chuyen-muc.html">Kinh tế nông nghiệp</a><a href="chuyen-muc.html">Nông thôn mới</a><a href="chuyen-muc.html">Khuyến nông</a><a href="chuyen-muc.html">Dân tộc và Miền núi</a><a href="chuyen-muc.html">Môi trường xanh</a><a href="chuyen-muc.html">Chung sức xây dựng nông thôn mới</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Hội và Cuộc sống</a><a href="chuyen-muc.html">Nông dân gửi tâm tư tới Thủ tướng</a><a href="chuyen-muc.html">Tin hoạt động hội</a><a href="chuyen-muc.html">Lắng nghe Nông dân</a><a href="chuyen-muc.html">Đời sống Nông thôn</a><a href="chuyen-muc.html">Chân dung cán bộ Hội</a><a href="chuyen-muc.html">Kinh tế tập thể</a><a href="chuyen-muc.html">Thi viết tìm hiểu truyền thống 95 năm Hội Nông dân Việt Nam</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Kinh tế</a><a href="chuyen-muc.html">Đầu tư - Tài chính</a><a href="chuyen-muc.html">Thị trường</a><a href="chuyen-muc.html">Năng lượng mới</a><a href="chuyen-muc.html">Giao thông - Xây dựng</a><a href="chuyen-muc.html">Báo chí dữ liệu</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Thể thao</a><a href="chuyen-muc.html">U17 World Cup 2026</a><a href="chuyen-muc.html">Bóng chuyền</a><a href="chuyen-muc.html">Bóng đá</a><a href="chuyen-muc.html">Chuyển nhượng</a><a href="chuyen-muc.html">Bên lề</a><a href="chuyen-muc.html">Các môn khác</a><a href="chuyen-muc.html">Phía sau</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Pháp luật</a><a href="chuyen-muc.html">Pháp đình</a><a href="chuyen-muc.html">An ninh trật tự</a><a href="chuyen-muc.html">Hồ sơ vụ án</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Văn hóa - Giải trí</a><a href="chuyen-muc.html">Chuyện của Sao</a><a href="chuyen-muc.html">Thời trang</a><a href="chuyen-muc.html">Phim ảnh</a><a href="chuyen-muc.html">Âm nhạc</a><a href="chuyen-muc.html">Đời sống văn hóa</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Bạn đọc</a><a href="chuyen-muc.html">Ý kiến bạn đọc</a><a href="chuyen-muc.html">Đường dây nóng</a><a href="chuyen-muc.html">Giải đáp pháp luật</a><a href="chuyen-muc.html">Điều tra</a><a href="chuyen-muc.html">Cải chính</a><a href="chuyen-muc.html">Hà Nội hôm nay</a><a href="chuyen-muc.html">Nhân ái</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Gia đình</a></div><div class="fm"><a class="fm-h" href="chuyen-muc.html">Đông Tây - Kim Cổ</a><a href="chuyen-muc.html">Danh nhân lịch sử</a><a href="chuyen-muc.html">Bí ẩn khoa học</a><a href="chuyen-muc.html">Quân sự</a><a href="chuyen-muc.html">Thâm cung bí sử</a><a href="chuyen-muc.html">Báo chí Evergreen</a></div></div>
<div class="f-info"><div class="f-l"><p><b>Trụ sở:</b> (thông tin demo), Hà Nội.</p><p><b>Điện thoại:</b> (thông tin demo)</p><p><b>Email:</b> (thông tin demo)</p><p><b>Đường dây nóng:</b> 0000 000 000</p><p><b>Liên hệ quảng cáo:</b> 0000 000 000</p></div>
<div class="f-r"><b class="f-h">Báo điện tử của Trung ương Hội Nông dân Việt Nam</b><p><b>Tổng Biên tập:</b> (thông tin demo)</p><p><b>Phó Tổng Biên tập:</b> (thông tin demo)</p><p>Giấy phép hoạt động báo điện tử: (thông tin demo)</p></div></div>
<div class="f-m"><p><b>Trụ sở:</b> (thông tin demo), Hà Nội.</p><div class="f-hot2"><div><p><b>Đường dây nóng:</b> <b>0000 000 000</b></p><p><b>Liên hệ quảng cáo:</b> <b>0000 000 000</b></p></div><span class="f-badge2"><i>★</i><span><b>NCSC</b> Website đạt chứng nhận<br><b>TÍN NHIỆM MẠNG</b></span></span></div></div>
<div class="f-bot"><span class="f-badge"><b>NCSC</b> · Website đạt chứng nhận <b>TÍN NHIỆM MẠNG</b></span><div class="f-copy">Bản quyền thuộc về Báo điện tử Dân Việt.<br>Mọi hình thức sao chép lại thông tin, hình ảnh phải được sự đồng ý bằng văn bản. (Trang demo vị trí quảng cáo, không phải trang chính thức.)</div>
<div class="f-soc"><i>f</i><i>t</i><i>in</i><i>✉</i></div></div></div></footer>
{leftimg}{rightimg}
<nav class="m-tabs"><a class="on" href="chuyen-muc.html"><i>☰</i>Chuyên mục</a><a href="index.html"><i>◇</i>Tin mới</a><a href="#"><i>☆</i>Tin nổi bật</a><a href="#"><i>▷</i>Media</a></nav>

</div>
{popup}
<script src="assets/demo.js"></script>
</body></html>'''
open('/home/phamvanphuc/tnp/demo_ads/index.html','w').write(page)
print(len(POS))
