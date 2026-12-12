#!/usr/bin/env python3
"""Japanese manga v3: FULL-BLEED cover panels (no letterbox), bubbles INSIDE drawing,
reveal RIGHT-TO-LEFT, bubble text size by emotion. Reused JA audio/subs."""
import subprocess, json, os, pathlib, math, sys
from PIL import Image, ImageDraw, ImageFont
BASE = pathlib.Path(__file__).resolve().parent
os.chdir(BASE)
IMG = {
 "p1": "images/media-generation-panel1-shop-0-181b8056-27f7-4dee-8975-96f8e7f38f6e.webp",
 "p2": "images/media-generation-panel2-cafe-0-f6b4b5f1-3903-4d62-aef9-bd73507ffb28.webp",
 "p3": "images/media-generation-panel3-doorway-0-ac6c3a20-e866-405c-a06a-c7cafc523991.webp",
 "p4": "images/media-generation-panel4-gift-0-8b960829-95f3-4293-beab-e701fac52426.webp",
}
FONT_JA_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
PAPER=(252,250,246); BLACK=(0,0,0)
CELLS=[(6,6,620,648),(632,6,640,648),(1278,6,636,648),(6,660,950,414),(962,660,952,414)]
ORDER=[2,1,0,4,3]  # RTL: top-right, top-middle, top-left, bottom-right, bottom-left
# (text, cols, font, fx, fy) fx/fy = bubble top-left as fraction of DRAWING rect.
# Positions chosen over background/body, avoiding faces/hands per panel.
# (text, cols, font, fx, fy, style) fx/fy fraction of CELL. Base font ~36 top / 34 bottom.
# Emotion: ja05 threat 56 (~1.6x, spiky), ja06/ja10 large 47 (~1.3x),
# ja07/ja14 small 27-29 (~0.8x, thin), ja13 42 (~1.15x), rest medium.
BUBBLES={
 "ja01":[("私はアン、21歳",3,36,0.60,0.02,"normal")],
 "ja02":[("母はしっかり者",3,36,0.60,0.02,"normal")],
 "ja03":[("最初は優しかった",2,36,0.02,0.02,"normal")],
 "ja04":[("本気だと信じてた",3,34,0.02,0.02,"normal")],
 "ja05":[("家族も無事じゃ済まないぞ",3,56,0.38,0.03,"spiky")],
 "ja06":[("スマホを取り上げられた",3,47,0.02,0.02,"large")],
 "ja07":[("三日間、連絡が取れない",3,29,0.63,0.02,"small")],
 "ja08":[("友達が両親に話した",3,36,0.35,0.02,"normal")],
 "ja09":[("父が来た",2,36,0.02,0.04,"normal")],
 "ja10":[("私の娘を閉じ込めさせない",4,47,0.02,0.10,"large")],
 "ja11":[("父は警察を呼んだ",3,36,0.38,0.02,"normal")],
 "ja12":[("すべて明らかになった",3,36,0.02,0.02,"normal")],
 "ja13":[("優しいのは弱いからじゃない",4,42,0.55,0.02,"large")],
 "ja14":[("父は娘を見捨てない",3,27,0.02,0.03,"small")],
 "closing":[("その笑顔の奥には",3,29,0.02,0.03,"small")],
}
# Smart focal points (fx, fy) in source image for cover crop, per clip.
# Faces are upper-half; bottom wide cells use a face band. ja04/ja05 use split recompose.
FOCAL={
 "ja01":(0.50,0.27),"ja02":(0.50,0.24),"ja03":(0.50,0.30),
 "ja06":(0.50,0.37),"ja07":(0.50,0.27),"ja08":(0.50,0.37),
 "ja09":(0.50,0.31),"ja10":(0.50,0.31),"ja11":(0.50,0.37),
 "ja12":(0.50,0.34),"ja13":(0.50,0.32),"ja14":(0.50,0.42),
 "closing":(0.50,0.42),
}
CLIPS=[
 ("ja01","p1",1.00),("ja02","p1",0.96),("ja03","p2",1.00),("ja04","p2",0.98),
 ("ja05","p2",1.00),("ja06","p3",1.00),("ja07","p1",1.00),("ja08","p3",0.96),
 ("ja09","p3",0.98),("ja10","p3",1.00),("ja11","p3",1.00),("ja12","p4",0.96),
 ("ja13","p4",1.00),("ja14","p4",0.98),
]
PAGE3_CLOSING=("closing","p4",1.00)
def dur(p):
    return float(json.loads(subprocess.check_output(
        ["ffprobe","-v","error","-show_entries","format=duration","-of","json",p]))["format"]["duration"])
def run(cmd):
    print(" ".join(str(c) for c in cmd),flush=True); subprocess.check_call(cmd)
def ja_font(size):
    return ImageFont.truetype(FONT_JA_BOLD,size,index=0)
def draw_bubble(canvas,rect,text,cols,size,fx,fy,style='normal'):
    dx,dy,dw,dh=rect
    per=math.ceil(len(text)/cols)
    bw=cols*(size+12)+30; bh=per*(size+6)+30
    bx=max(dx+3,min(dx+int(fx*dw),dx+dw-bw-3))
    by=max(dy+3,min(dy+int(fy*dh),dy+dh-bh-3))
    draw=ImageDraw.Draw(canvas)
    # SHORT tail only (~30px from bubble edge toward centre) so it never
    # reaches across the drawing or over a face/hand.
    cx,cy=dx+dw//2,dy+dh//2; bcx,bcy=bx+bw//2,by+bh//2
    if abs(cx-bcx)>abs(cy-bcy):
        base_x=bx+bw-4 if cx>bcx else bx+4
        tip_x=base_x+(30 if cx>bcx else -30)
        tip_x=max(dx+4,min(tip_x,dx+dw-4))
        draw.polygon([(base_x,bcy-14),(base_x,bcy+14),(tip_x,bcy)],
                     fill=(255,255,255),outline=BLACK)
    else:
        base_y=by+bh-4 if cy>bcy else by+4
        tip_y=base_y+(30 if cy>bcy else -30)
        tip_y=max(dy+4,min(tip_y,dy+dh-4))
        draw.polygon([(bcx-14,base_y),(bcx+14,base_y),(bcx,tip_y)],
                     fill=(255,255,255),outline=BLACK)
    if style=="spiky":
        # shout starburst around bubble
        cx0,cy0=bx+bw//2,by+bh//2; pts=[]
        for k in range(36):
            ang=2*math.pi*k/36; rr=1.38 if k%2==0 else 1.02
            pts.append((cx0+math.cos(ang)*bw/2*rr, cy0+math.sin(ang)*bh/2*rr))
        draw.polygon(pts,fill=(255,255,255),outline=BLACK,width=5)
    width={"spiky":6,"large":5,"small":2}.get(style,4)
    draw.rounded_rectangle([bx,by,bx+bw,by+bh],radius=min(52,bh//2,bw//2),
                           fill=(255,255,255),outline=BLACK,width=width)
    font=ja_font(size); col_w=size+12; char_h=size+6
    text_w=cols*col_w-12; text_h=per*char_h
    start_x=bx+(bw+text_w)//2; start_y=by+(bh-text_h)//2
    for i,ch in enumerate(text):
        col,row=divmod(i,per)
        ccx=start_x-col*col_w-size//2; ccy=start_y+row*char_h+char_h//2
        if ch in "、。":
            draw.text((ccx+size*0.18,ccy-size*0.32),ch,font=font,fill=(20,20,20),anchor="mm")
        else:
            draw.text((ccx,ccy),ch,font=font,fill=(20,20,20),anchor="mm")
    print(f"  bubble INSIDE '{text}' font={size} cols={cols} {bw}x{bh} at drawing+({bx-dx},{by-dy}) of {dw}x{dh}")
def cover_crop(im,w,h,fx,fy):
    scale=max(w/im.width,h/im.height)
    nw,nh=math.ceil(im.width*scale),math.ceil(im.height*scale)
    im=im.resize((nw,nh),Image.LANCZOS)
    x0=int(min(max(fx*nw-w/2,0),nw-w)); y0=int(min(max(fy*nh-h/2,0),nh-h))
    return im.crop((x0,y0,x0+w,y0+h))
def split_p2(w,h,variant):
    # Bottom-wide p2 recomposed: girl left (wide) + Nam right (narrower, taller
    # aspect) so BOTH faces stay whole full-bleed. Exact boxes, no distortion.
    im=Image.open(IMG["p2"]).convert("RGB")
    lw=551; rw=w-lw-6
    left=im.crop((0,820,640,1301)).resize((lw,h),Image.LANCZOS)
    right=im.crop((430,190,1120,916)).resize((rw,h),Image.LANCZOS)
    out=Image.new("RGB",(w,h),BLACK)
    out.paste(left,(0,0)); out.paste(right,(lw+6,0))
    return out
def design_cell(canvas,cell,panel,scale,key):
    x,y,w,h=cell
    if key=="ja04":
        tile=split_p2(w,h,0)
    elif key=="ja05":
        tile=split_p2(w,h,1)
    else:
        im=Image.open(IMG[panel]).convert("RGB")
        fx,fy=FOCAL.get(key,(0.5,0.28))
        tile=cover_crop(im,w,h,fx,fy)
    # Draw bubble on tile first so spiky outline is clipped to the cell
    # (never leaks into neighbouring cells / black-masked area).
    for text,cols,size,fx,fy,style in BUBBLES[key]:
        draw_bubble(tile,(0,0,w,h),text,cols,size,fx,fy,style)
    canvas.paste(tile,(x,y))  # full-bleed edge-to-edge, no letterbox
    print(f"  cell{cell} {panel} FULL-BLEED cover {w}x{h} key={key}")
def design_page(p,specs):
    canvas=Image.new("RGB",(1920,1080),BLACK)
    for pos,(key,panel,scale) in enumerate(specs):
        print(f" page{p+1} story-pos{pos+1} -> cell{ORDER[pos]}")
        design_cell(canvas,CELLS[ORDER[pos]],panel,scale,key)
    out=BASE/f"page_ja_v3_{p+1}_full.png"; canvas.save(out)
    print("designed",out.name); return canvas
pages=[]
for p in range(3):
    specs=[(clip,panel,scale) for clip,panel,scale in CLIPS[p*5:(p+1)*5]]
    if p==2: specs.append(PAGE3_CLOSING)
    assert len(specs)==5
    pages.append(design_page(p,specs))
if "--pages-only" in sys.argv:
    print("PAGES ONLY"); sys.exit(0)
FRAMES=BASE/"frames_ja_v3"; SEGDIR=BASE/"segments_ja_v3"
FRAMES.mkdir(exist_ok=True); SEGDIR.mkdir(exist_ok=True)
stills=[]
for idx,(clip,_,_) in enumerate(CLIPS):
    page_idx,pos=divmod(idx,5)
    frame=pages[page_idx].copy(); draw=ImageDraw.Draw(frame)
    revealed=set(ORDER[:pos+1])
    for j in range(5):
        if j not in revealed:
            x,y,w,h=CELLS[j]; draw.rectangle([x,y,x+w-1,y+h-1],fill=BLACK)
    still=FRAMES/f"step{idx+1:02d}_{clip}.png"; frame.save(still); stills.append(still)
    print(f"step{idx+1:02d} {clip} page{page_idx+1} revealed={sorted(revealed)}")
intro=Image.new("RGB",(1920,1080),BLACK)
p1=Image.open(IMG["p1"]).convert("RGB"); r=1080/p1.height
p1=p1.resize((int(p1.width*r),1080),Image.LANCZOS)
intro.paste(p1,(1920-p1.width-60,0)); d=ImageDraw.Draw(intro)
d.text((110,330),"私の父はただの",font=ja_font(92),fill=(255,255,255),stroke_width=2,stroke_fill=BLACK)
d.text((110,460),"バイク修理屋…",font=ja_font(92),fill=(255,255,255),stroke_width=2,stroke_fill=BLACK)
d.text((114,640),"漫画ボイスドラマ",font=ja_font(46),fill=(255,255,255),stroke_width=1,stroke_fill=BLACK)
intro.save(FRAMES/"intro.png")
end=Image.new("RGB",(1920,1080),(249,168,212)); d=ImageDraw.Draw(end)
for txt,size,yy in [("ご視聴ありがとうございました",68,390),("この物語はフィクションです",48,520),("チャンネル登録お願いします",48,610)]:
    d.text((960,yy),txt,font=ja_font(size),fill=(31,41,55),anchor="ma")
end.save(FRAMES/"end.png")
def still_seg(still,audio,seconds,out):
    if audio:
        run(["ffmpeg","-y","-v","error","-loop","1","-framerate","6","-i",str(still),"-i",str(audio),
             "-filter_complex",f"[0:v]scale=1920:1080,format=yuv420p,fps=6,fade=t=in:st=0:d=0.2[v];[1:a]apad,atrim=0:{seconds},asetpts=PTS-STARTPTS[a]",
             "-map","[v]","-map","[a]","-t",str(seconds),"-c:v","libx264","-preset","ultrafast","-tune","stillimage","-crf","20",
             "-c:a","aac","-b:a","128k","-ar","44100",str(out)])
    else:
        run(["ffmpeg","-y","-v","error","-loop","1","-framerate","6","-i",str(still),
             "-f","lavfi","-i","anullsrc=r=44100:cl=stereo",
             "-filter_complex",f"[0:v]scale=1920:1080,format=yuv420p,fps=6,fade=t=in:st=0:d=0.3[v];[1:a]atrim=0:{seconds},asetpts=PTS-STARTPTS[a]",
             "-map","[v]","-map","[a]","-t",str(seconds),"-c:v","libx264","-preset","ultrafast","-tune","stillimage","-crf","20",
             "-c:a","aac","-b:a","128k","-ar","44100",str(out)])
files=[]; seg=SEGDIR/"seg00_intro.mp4"; still_seg(FRAMES/"intro.png",None,3,seg)
files.append(str(seg)); tcur=3.0
for i,(clip,_,_) in enumerate(CLIPS):
    ap=BASE/f"audio_ja/{clip}.mp3"; ad=dur(str(ap)); D=round(ad+0.5,2)
    out=SEGDIR/f"seg{i+1:02d}_{clip}.mp4"; still_seg(stills[i],ap,D,out)
    files.append(str(out)); print(f"seg {clip} audio={ad:.2f} dur={D} {tcur:.2f}-{tcur+D:.2f}",flush=True); tcur+=D
seg=SEGDIR/"seg99_end.mp4"; still_seg(FRAMES/"end.png",None,3,seg); files.append(str(seg))
print("TOTAL expected",tcur+3.0)
concat=BASE/"concat_ja_v3.txt"
concat.write_text("".join(f"file '{fn}'\n" for fn in files))
run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(BASE/"concat_ja_v3_nosub.mp4")])
run(["ffmpeg","-y","-v","error","-i",str(BASE/"concat_ja_v3_nosub.mp4"),
     "-vf","subtitles=subs_ja.ass:fontsdir=/usr/share/fonts/opentype/noto,fps=30",
     "-c:v","libx264","-preset","veryfast","-tune","stillimage","-crf","22","-pix_fmt","yuv420p",
     "-c:a","copy",str(BASE/"manga-mau-ja-v3.mp4")])
print("DONE manga-mau-ja-v3.mp4")
