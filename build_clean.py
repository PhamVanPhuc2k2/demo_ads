"""Imported by build_mobile.py: trims the "Vị trí quảng cáo" menu to entries that are usable."""
import re
R='/home/phamvanphuc/tnp/demo_ads/'
LABEL={'?type=top-trangchu':'Tất cả TOP trang chủ','?type=top-chuyenmuc':'Tất cả TOP chuyên mục','?type=top-tieumuc':'Tất cả TOP tiểu mục'}

def clean_menu(h, device):
    """device: 'desktop' | 'mobile'. Keeps only menu entries whose target exists and matches the device."""
    m=re.search(r'(<aside id="leftMenu">)(.*?)(</aside>)',h,re.S)
    inner=m.group(2)
    after=h[m.end():]
    ids=set(re.findall(r'\bid="([^"]+)"',h))
    classes=set(c for cl in re.findall(r'\bclass="([^"]*)"',after) for c in cl.split())
    parts=re.split(r'(<h4>.*?</h4>)',inner,flags=re.S)
    out=[parts[0]]
    for k in range(1,len(parts),2):
        head,body=parts[k],parts[k+1]
        title=re.sub(r'<[^>]+>','',head)
        # device split
        if device=='desktop' and 'Mobile' in title: continue
        if device=='mobile' and 'Desktop' in title and False: continue
        items=re.findall(r'<a [^>]*>.*?</a>',body,re.S)
        keep=[]
        for a in items:
            hr=re.search(r'href="([^"]*)"',a).group(1)
            if hr=='index.html' and 'Toàn bộ' in a: continue             # duplicate of "Trang chủ"
            if hr.startswith('#'):
                tid=hr[1:]
                if tid not in ids: continue
                if device=='desktop' and (tid.startswith('m-') or tid.startswith('tc-m-')): continue
                if device=='mobile' and (tid.startswith('tc-d-') or (title.startswith('Display ads · Desktop') and tid!='popup')): continue
            elif hr.startswith('?type='):
                cls=hr[6:]
                if hr in LABEL: continue                                  # same set as "Tất cả tin bài PR"
                if cls not in classes and cls not in ('zone-desktop','zone-mobile','tinbaipr'): continue
                if device=='desktop' and cls=='zone-mobile': continue
                if device=='mobile' and cls=='zone-desktop': continue
                if cls in ('zone-desktop','zone-mobile') and len([x for x in items if x.count('#')>=0])<=2: continue
                a=re.sub(r'>[^<]*</a>$',lambda mm:'>'+LABEL.get(hr,re.sub(r'<[^>]+>','',mm.group(0))[1:-4])+'</a>',a) if hr in LABEL else a
            a=re.sub(r'<small>(top-trangchu|top-chuyenmuc|top-tieumuc|tinbaipr)</small>','',a)
            a=a.replace('· desktop','').replace('· mobile','')
            keep.append(a)
        # skip empty sections (only a "group" link left)
        real=[a for a in keep if 'href="#' in a or 'href="index.html"' in a or 'href="chuyen-muc' in a or 'href="tieu-muc' in a or 'href="chi-tiet' in a]
        if not real: continue
        title2=title
        if device=='mobile' and title.startswith('Display ads · Desktop'): title2='Popup'
        head2=f'<h4>{title2}</h4>'
        out.append(head2+''.join(keep))
    return h[:m.start()]+m.group(1)+''.join(out)+m.group(3)+after
