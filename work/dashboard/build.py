"""Tính toàn bộ số của Chặng 2 từ data/ và dựng dashboard.html (chỉ số tổng hợp).
Chạy từ thư mục gốc của repo:  python work/dashboard/build.py
"""
import json, sys
from pathlib import Path
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[2]
rd = lambda f: pd.read_csv(ROOT / "data" / f, encoding="utf-8-sig")
learners = rd("01_learners.csv")
S, V, VID = rd("02_app_sessions.csv"), rd("04_video_events.csv"), rd("03_videos.csv")
C, A, N, E = rd("05_tutor_chat.csv"), rd("06_ai_classmate_messages.csv"), rd("07_notebook_entries.csv"), rd("08_notebook_events.csv")
for d in (S, V, C, A, E):
    d["t"] = pd.to_datetime(d.thoi_diem_vn)
N["t"] = pd.to_datetime(N.tao_luc_vn)

EXCLUDE = ["dev", "labcoach-k3"]
LAUNCH = pd.Timestamp("2026-11-17")
COMMON = pd.Timestamp("2026-10-07")
# Chặng 4: Học chủ động = ≥ SEG_DAYS ngày có hoạt động VÀ (≥ SEG_OWN tin tự viết HOẶC ≥ SEG_NB ý trong sổ)
SEG_DAYS, SEG_OWN, SEG_NB = 5, 10, 2
END = pd.Timestamp("2026-11-30")
DUR = VID.set_index("video").do_dai_giay.dropna()
# Hai câu app tự điền (data dictionary, file 05), có thể có @tên đứng trước
txt = C.cau_hoc_vien_viet.fillna("").str.strip().str.lower().str.replace(r"^(@\S+\s+)+", "", regex=True)
C["button"] = txt.str.startswith("giải thích giúp mình đoạn này trong bài giảng") | txt.str.startswith("vì sao mình chọn sai câu này")


def union(segs):
    out = []
    for a, b in sorted(segs):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def video_pairs(v):
    """Một dòng cho mỗi cặp người × video có dấu vết."""
    rows = []
    for (u, vid), g in v.sort_values("t").groupby(["ma_hv", "video"]):
        segs, raw, t70, t80 = [], 0.0, None, None
        dur = DUR.get(vid)
        for t, s in zip(g.t, g.cac_doan_da_xem):
            if isinstance(s, str):
                new = [tuple(map(float, p.split("-"))) for p in s.split(";") if p]
                segs += new
                raw += sum(b - a for a, b in new)
                if dur:
                    cov = sum(b - a for a, b in union(segs)) / dur
                    if cov >= 0.7 and t70 is None: t70 = t
                    if cov >= 0.8 and t80 is None: t80 = t
        merged = union(segs)
        rows.append(dict(
            ma_hv=u, video=vid, ngay_hoc=g.ngay_hoc.iloc[0], dur=dur,
            opened=(g.su_kien == "video_opened").sum(),
            ended=(g.su_kien == "video_ended").any(),
            cov=sum(b - a for a, b in merged) / dur if dur else None,
            raw=raw / dur if dur else None, t70=t70, t80=t80, segs=merged,
            skipq=(g.tua_qua_cau_hoi == 1).any()))
    return pd.DataFrame(rows)


def pct(a, b):
    return [int(a), int(b), round(100 * a / b, 1) if b else None]


def compute(excluded):
    keep = set(learners[~learners.nhom_lop.isin(excluded)].ma_hv)
    f = lambda d: d[d.ma_hv.isin(keep)].copy()
    s, v, c, a, n, e = map(f, (S, V, C, A, N, E))
    acts = pd.concat([d[["ma_hv", "t"]] for d in (s, v, c, n, e)])
    acts["day"] = acts.t.dt.normalize()
    active = set(acts.ma_hv)
    P = video_pairs(v)
    Po = P[(P.opened > 0) & P.dur.notna()]
    r = dict(accounts=len(keep), active=len(active))
    r["done80_pairs"] = pct(Po.t80.notna().sum(), len(Po))
    r["done70_pairs"] = pct((Po["cov"] >= 0.7).sum(), len(Po))
    r["ended_pairs"] = pct(Po.ended.sum(), len(Po))
    r["ended_not80"] = pct((Po.ended & (Po["cov"] < 0.8)).sum(), Po.ended.sum())
    r["raw80_pairs"] = pct((Po.raw >= 0.8).sum(), len(Po))
    r["raw_over100"] = int((Po.raw > 1.0).sum())
    opens = int(v[v.video.isin(DUR.index)].su_kien.eq("video_opened").sum())
    r["done80_per_open"] = pct(Po.t80.notna().sum(), opens)
    done_people = set(P[P.t80.notna()].ma_hv)
    r["people_done80_active"] = pct(len(done_people), len(active))
    viewers = set(Po.ma_hv)
    r["people_done80_viewers"] = pct(len(done_people & viewers), len(viewers))
    r["people_ended_active"] = pct(len(set(P[P.ended].ma_hv)), len(active))

    # Activation 7 ngày
    first = acts.groupby("ma_hv").t.min()
    first = first[(first >= "2026-10-06") & (first < "2026-11-24")]
    t80 = P.dropna(subset=["t80"]).groupby("ma_hv").t80.min()
    delta = t80.reindex(first.index) - first
    r["activation"] = pct((delta <= pd.Timedelta(days=7)).sum(), len(first))

    # Retention
    done = P.dropna(subset=["t80"])
    own = c[~c.button]
    back = pd.concat([done[["ma_hv", "t80"]].rename(columns={"t80": "t"}), own[["ma_hv", "t"]], n[["ma_hv", "t"]]])
    back["day"] = back.t.dt.normalize()
    act_day = t80[t80.index.isin(first.index)].dt.normalize()

    def retention(events, lo, hi, who):
        base = who[who + pd.Timedelta(days=hi) <= END]
        m = events.merge(base.rename("d0"), left_on="ma_hv", right_index=True)
        k = (m.day - m.d0).dt.days
        return pct(m[k.between(lo, hi)].ma_hv.nunique(), len(base))

    all_act = t80.dt.normalize()
    r["ret_w1"], r["ret_w2"] = retention(back, 7, 13, all_act), retention(back, 14, 20, all_act)
    opens_app = s[s.su_kien == "session_started"].assign(day=lambda x: x.t.dt.normalize())
    r["ret_w1_session"] = retention(opens_app, 7, 13, all_act)
    # H1: activation trong ngày đầu so với muộn hơn
    gap = (all_act - acts.groupby("ma_hv").day.min().reindex(all_act.index)).dt.days
    r["h1_same_day"] = retention(back, 7, 13, all_act[gap == 0])
    r["h1_later"] = retention(back, 7, 13, all_act[gap > 0])

    # N5: quay lại theo phiên hay theo ngày
    ns = s[s.su_kien == "session_started"].ma_hv.value_counts()
    nd = acts.groupby("ma_hv").day.nunique()
    r["back_sessions"] = pct((ns >= 2).sum(), len(active))
    r["back_days"] = pct((nd >= 2).sum(), len(active))

    # N2: khoảng chung
    cw = acts[acts.t >= COMMON]
    r["active_common"] = pct(cw.ma_hv.nunique(), len(keep))
    r["chat_no_session"] = int(len(set(c.ma_hv) - set(s.ma_hv)))
    r["active_session_only_def"] = int(s.ma_hv.nunique())

    # Trợ giảng AI, cùng khoảng từ 07/10
    base = set(cw.ma_hv)
    cc = c[c.t >= COMMON]
    r["tutor_own"] = pct(len(set(cc[~cc.button].ma_hv) & base), len(base))
    r["tutor_any"] = pct(len(set(cc.ma_hv) & base), len(base))
    r["tutor_all_accounts"] = pct(c.ma_hv.nunique(), len(keep))
    r["button_msgs"] = pct(c.button.sum(), len(c))
    shown = a[a.t >= COMMON][["ma_hv", "loi_ai_ma"]].drop_duplicates()
    rep = cc.dropna(subset=["dang_tra_loi_loi_ai_ma"])[["ma_hv", "dang_tra_loi_loi_ai_ma"]].drop_duplicates()
    hit = shown.merge(rep, left_on=["ma_hv", "loi_ai_ma"], right_on=["ma_hv", "dang_tra_loi_loi_ai_ma"])
    r["reply_rate"] = pct(len(hit), len(shown))

    # H2
    pv = Po[Po.ma_hv.isin(set(own.ma_hv))]
    po = Po[~Po.ma_hv.isin(set(own.ma_hv))]
    r["h2_own"] = pct(pv.t80.notna().sum(), len(pv))
    r["h2_none"] = pct(po.t80.notna().sum(), len(po))

    # Sổ hiểu bài
    since = set(acts[acts.t >= LAUNCH].ma_hv)
    openers = set(e[e.su_kien == "so_hieu_bai_opened"].ma_hv)
    writers = set(n.ma_hv)
    for name, who in (("nb_open", openers), ("nb_write", writers)):
        r[name + "_since"] = pct(len(who & since), len(since))
        r[name + "_active"] = pct(len(who), len(active))
        r[name + "_all"] = pct(len(who), len(keep))
    rev = e[e.su_kien == "so_hieu_bai_reviewed"]
    r["nb_funnel"] = dict(active_since=len(since), opened=len(openers & since), wrote=len(writers & since),
                          reviewed=rev.ma_hv.nunique(), rewrote=rev[rev.lan_nho_nhan_xet >= 2].ma_hv.nunique())
    days = pd.date_range(LAUNCH, END)
    daily = lambda d: d.assign(day=d.t.dt.normalize()).groupby("day").ma_hv.nunique().reindex(days, fill_value=0).tolist()
    r["nb_daily"] = dict(days=[x.strftime("%d/%m") for x in days],
                         open=daily(e[e.su_kien == "so_hieu_bai_opened"]), write=daily(n),
                         rewrite=daily(rev[rev.lan_nho_nhan_xet >= 2]))

    # Tuần: North Star và độ sâu video
    week = lambda t: (t - pd.to_timedelta(t.dt.weekday, unit="D")).dt.normalize()
    done = done.assign(w=week(done.t80))
    words = pd.concat([own[["ma_hv", "ngay_hoc"]], n[["ma_hv", "ngay_hoc"]]]).drop_duplicates()
    ns_rows = done.merge(words, on=["ma_hv", "ngay_hoc"])[["w", "ma_hv", "ngay_hoc"]]
    ns_first = done.merge(words, on=["ma_hv", "ngay_hoc"]).groupby(["ma_hv", "ngay_hoc"]).t80.min()
    nsw = week(ns_first).value_counts().sort_index()
    vw = done.groupby(["w", "ma_hv"]).size()
    aw = acts.assign(w=week(acts.t))[["w", "ma_hv"]].drop_duplicates()
    weeks = pd.date_range("2026-10-05", "2026-11-30", freq="7D")
    r["weeks"] = []
    for w in weeks:
        ids = aw[aw.w == w].ma_hv
        x = vw.loc[w].reindex(ids, fill_value=0) if w in vw.index.get_level_values(0) else pd.Series(0, index=ids)
        r["weeks"].append(dict(week=w.strftime("%d/%m"), active=len(ids), northstar=int(nsw.get(w, 0)),
                               median_done=float(x.median()) if len(x) else 0))
    pairs_done = done[["ma_hv", "ngay_hoc"]].drop_duplicates()
    r["northstar_share"] = pct(len(ns_first), len(pairs_done))

    # Canh chừng
    d80 = Po[Po.t80.notna()]
    r["guard_skipq"] = pct(d80.skipq.sum(), len(d80))

    # Biểu đồ
    marks = range(0, 101, 5)
    r["dropoff"] = []
    for m in marks:
        hit_n = sum(any(x <= min(m / 100 * d, d - 1) < y or (m == 100 and y >= d - 1) for x, y in segs)
                    for segs, d in zip(Po.segs, Po.dur))
        r["dropoff"].append([m, round(100 * hit_n / len(Po), 1)])
    pos = c.dropna(subset=["vi_tri_trong_video_giay", "ngay_hoc"])
    r["scatter"] = [[int(p), int(d), int(b)] for p, d, b in zip(pos.vi_tri_trong_video_giay, pos.ngay_hoc, pos.button)]
    r["scatter_n"] = pct(len(pos), len(c))
    lab = pd.read_csv(ROOT / "work" / "3-labeling" / "labels.csv", encoding="utf-8-sig")
    share = (lab.nhan_A.value_counts(normalize=True) * 100).round(1)
    r["labels"] = dict(n=len(lab), a=[[k, float(x)] for k, x in share.items()])
    r["seg"] = segments(acts, Po, c, a, n, e, cc, shown, since, learners)
    return r, Po


def segment_of(U, days=SEG_DAYS, own=SEG_OWN, nb=SEG_NB):
    pro = (U.days >= days) & ((U.own >= own) | (U.nb >= nb))
    return pd.Series(["Ghé qua" if d <= 2 else "Học đều" for d in U.days], index=U.index).mask(pro, "Học chủ động")


def segments(acts, Po, c, a, n, e, cc, shown, since, L):
    """Chặng 4: chia người hoạt động theo số ngày có hoạt động, số tin tự viết, số ý trong sổ."""
    U = pd.DataFrame(index=sorted(set(acts.ma_hv)))
    U["days"] = acts.groupby("ma_hv").day.nunique()
    U["own"] = c[~c.button].groupby("ma_hv").size()
    U["btn"] = c[c.button].groupby("ma_hv").size()
    U["nb"] = n.groupby("ma_hv").size()
    U["done"] = Po[Po.t80.notna()].groupby("ma_hv").size()
    U = U.fillna(0).astype(int)
    U["seg"] = segment_of(U)
    out = dict(rows=[], sens=[])
    opened_nb = set(e[e.su_kien == "so_hieu_bai_opened"].ma_hv)
    rep = cc.dropna(subset=["dang_tra_loi_loi_ai_ma"])[["ma_hv", "dang_tra_loi_loi_ai_ma"]].drop_duplicates()
    for g in ["Ghé qua", "Học đều", "Học chủ động"]:
        ids = set(U[U.seg == g].index)
        G = U.loc[sorted(ids)]
        po = Po[Po.ma_hv.isin(ids)]
        sh = shown[shown.ma_hv.isin(ids)]
        hit = sh.merge(rep, left_on=["ma_hv", "loi_ai_ma"], right_on=["ma_hv", "dang_tra_loi_loi_ai_ma"])
        msgs = c[c.ma_hv.isin(ids)]
        sn = ids & since
        out["rows"].append(dict(
            seg=g, n=pct(len(ids), len(U)),
            med_days=float(G.days.median()),
            pairs_done=pct(po.t80.notna().sum(), len(po)),
            med_done=float(G.done.median()),
            any_own=pct((G.own > 0).sum(), len(G)),
            med_own=float(G.own.median()),
            btn_share=pct(msgs.button.sum(), len(msgs)),
            reply=pct(len(hit), len(sh)),
            nb_open=pct(len(opened_nb & sn), len(sn)),
            nb_write=pct(len(set(n.ma_hv) & sn), len(sn))))
    for d, o, b in [(5, 10, 2), (4, 10, 2), (3, 10, 2), (5, 8, 2), (5, 15, 2), (5, 10, 99)]:
        out["sens"].append([d, o, b, int((segment_of(U, d, o, b) == "Học chủ động").sum())])
    pro = U[U.seg == "Học chủ động"].join(L.set_index("ma_hv").nhom_lop)
    out["pro_groups"] = pro.nhom_lop.value_counts().to_dict()
    out["pro_btn_heavy"] = int((pro.btn > pro.own).sum())
    out["pro_ids"] = pro.sort_values(["own", "nb"], ascending=False).index.tolist()
    return out


R, PO = compute(EXCLUDE)
RAW, _ = compute([])


def hand_check_sample():
    """10 cặp người × video ngẫu nhiên để KIỂM TAY. Không in kết quả luật cùng chỗ."""
    smp = PO.sample(10, random_state=7)
    cols = ["ma_hv", "video", "dur"]
    smp[cols].assign(ket_luan_tay="").to_csv(ROOT / "work" / "kiem-tay-10.csv", index=False, encoding="utf-8-sig")
    return [(u, vid, round(float(x), 3), bool(x >= 0.8)) for u, vid, x in zip(smp.ma_hv, smp.video, smp["cov"])]


HTML = r"""<!doctype html><html lang="vi"><meta charset="utf-8"><title>Preclass · dashboard</title>
<style>
body{font:14px/1.45 system-ui,sans-serif;color:#1d2330;background:#fff;max-width:1100px;margin:24px auto;padding:0 20px}
h1{font-size:22px;margin:0}h2{border-bottom:2px solid #2f5f9e;padding-bottom:4px;margin-top:32px}h3{margin:22px 0 4px}
.sub{color:#5b6474}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.card{border:1px solid #d8dde6;border-radius:8px;padding:12px}.card b{font-size:28px;display:block}
.tag{font-size:11px;border:1px solid #2f5f9e;color:#2f5f9e;border-radius:4px;padding:0 5px;margin-left:6px}
svg{width:100%;height:auto;font-size:11px;fill:#5b6474}table{border-collapse:collapse}td,th{border:1px solid #d8dde6;padding:3px 10px;text-align:right}
</style>
<h1>Preclass: người học có hiểu bài trước buổi lớp không?</h1>
<p class="sub" id="meta"></p>
<h2>A. Tổng quan</h2><div class="cards" id="cards"></div>
<h2>B. Theo tính năng</h2>
<h3>Video: người học bỏ dở ở đâu?</h3><div class="sub" id="dropnote"></div><div id="drop"></div>
<h3>Trợ giảng AI: được hỏi ở đoạn nào của bài?</h3><div class="sub" id="scnote"></div><div id="scatter"></div>
<div class="sub" id="lab"></div>
<h3>Sổ hiểu bài: từ ngày ra mắt, ai dùng tới đâu?</h3><div class="sub" id="nbnote"></div><div id="nb"></div>
<h2>C. Phân nhóm người dùng</h2><p class="sub" id="segnote"></p><div id="seg"></div><p class="sub" id="segsens"></p>
<script>
const R=__DATA__;
const $=id=>document.getElementById(id), p=x=>String(x[2]).replace('.',',')+'%', n=x=>x[0].toLocaleString('vi')+' / '+x[1].toLocaleString('vi');
$('meta').textContent=`Data 10/09–30/11/2026. Đã loại nhóm dev, labcoach-k3. ${R.accounts} tài khoản, ${R.active} người có dấu vết.`;
const wk=R.weeks.slice(-4,-1), last=wk[2], prev=wk[1];
const cards=[
['Học có phản hồi (North Star), tuần '+last.week,last.northstar,`Cặp người × ngày học vừa xem hết ≥1 video vừa có tin tự viết hoặc ý trong sổ. Tuần ${prev.week}: ${prev.northstar}. Cả kỳ: ${n(R.northstar_share)} cặp đã xem hết có kèm tự diễn đạt (${p(R.northstar_share)}).`,'Outcome (proxy)'],
['Activation 7 ngày',p(R.activation),`Người mới xem hết ≥1 video (≥80%) trong 7 ngày từ dấu vết đầu. ${n(R.activation)} người mới (06/10–23/11).`,'Outcome'],
['Retention tuần 1',p(R.ret_w1),`Ngày 7–13 sau activation có xem hết, tự nhắn hoặc viết sổ. ${n(R.ret_w1)}. Tuần 2: ${p(R.ret_w2)} (${n(R.ret_w2)}).`,'Outcome'],
['Cặp người × video xem hết',p(R.done80_pairs),`Đoạn đã phát (gộp trùng) ≥80% độ dài. ${n(R.done80_pairs)} cặp đã mở. Ngưỡng 70%: ${p(R.done70_pairs)}.`,'Outcome'],
['Dùng trợ giảng AI (tự viết)',p(R.tutor_own),`Người có ≥1 tin không do nút điền, từ 07/10. ${n(R.tutor_own)} người hoạt động. Gồm cả nút bấm: ${p(R.tutor_any)}. Chưa loại tin cộc lốc, ngoài bài.`,'Output'],
['Canh chừng: xem hết nhưng tua qua câu hỏi',p(R.guard_skipq),`${n(R.guard_skipq)} cặp xem hết có ≥1 lần tua vượt câu hỏi giữa video.`,'Chỉ số canh chừng']];
$('cards').innerHTML=cards.map(c=>`<div class="card">${c[0]}<span class="tag">${c[3]}</span><b>${c[1]}</b><span class="sub">${c[2]}</span></div>`).join('');
const W=1050;
function svg(h,body){return `<svg viewBox="0 0 ${W} ${h}">${body}</svg>`}
const line=(x1,y1,x2,y2)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#d8dde6"/>`;
const text=(x,y,t,a='middle')=>`<text x="${x}" y="${y}" text-anchor="${a}">${t}</text>`;
// drop-off
{let X=m=>50+m*9.8,Y=v=>220-v*2,b='';
for(let v=0;v<=100;v+=25)b+=line(50,Y(v),X(100),Y(v))+text(44,Y(v)+4,v+'%','end');
for(let m=0;m<=100;m+=10)b+=text(X(m),238,m+'%');
b+=`<polyline fill="none" stroke="#2f5f9e" stroke-width="3" points="${R.dropoff.map(d=>X(d[0])+','+Y(d[1])).join(' ')}"/>`;
R.dropoff.filter(d=>d[0]%20==0).forEach(d=>b+=`<circle cx="${X(d[0])}" cy="${Y(d[1])}" r="3" fill="#2f5f9e"/>`+text(X(d[0]),Y(d[1])-8,Math.round(d[1])+'%'));
$('drop').innerHTML=svg(245,b);
$('dropnote').textContent=`% cặp người × video đã mở (n = ${R.done80_pairs[1]}) có phát tới mốc đó. Trục ngang: vị trí trong video.`}
// scatter
{const mx=600,X=s=>50+Math.min(s,mx)/mx*980,days=Math.max(...R.scatter.map(d=>d[1])),Y=d=>10+d*10;let b='';
for(let d=1;d<=days;d+=3)b+=line(50,Y(d),1030,Y(d))+text(44,Y(d)+4,'ngày '+d,'end');
for(let s=0;s<=mx;s+=60)b+=text(X(s),Y(days)+24,(s/60)+(s==mx?'+ phút':' phút'));
R.scatter.forEach((d,i)=>b+=`<circle cx="${X(d[0])}" cy="${Y(d[1])+(i%7-3)}" r="2.2" fill="${d[2]?'#d9822b':'#2f5f9e'}" opacity=".45"/>`);
$('scatter').innerHTML=svg(Y(days)+30,b);
$('scnote').innerHTML=`Mỗi chấm một tin có vị trí (${n(R.scatter_n)} tin). <span style="color:#2f5f9e">● tự viết</span> · <span style="color:#d9822b">● do nút điền</span>. Tỷ lệ đáp lời bạn học AI: ${p(R.reply_rate)} (${n(R.reply_rate)} lời đã hiện, từ 07/10).`}
$('lab').textContent='Mức chủ động (mẫu ngẫu nhiên n = '+R.labels.n+' tin, model gắn nhãn A, khớp nhãn tay 29/30): '+R.labels.a.map(x=>x[0]+' '+String(x[1]).replace('.',',')+'%').join(' · ');
// notebook
{const d=R.nb_daily,mx=Math.max(...d.open,1),X=i=>60+i*72,Y=v=>180-v/mx*150;let b='';
[0,Math.round(mx/2),mx].forEach(v=>b+=line(50,Y(v),1040,Y(v))+text(44,Y(v)+4,v,'end'));
d.days.forEach((day,i)=>{[['open','#b8c7de'],['write','#2f5f9e'],['rewrite','#d9822b']].forEach((s,j)=>{const v=d[s[0]][i];b+=`<rect x="${X(i)+j*16}" y="${Y(v)}" width="15" height="${180-Y(v)}" fill="${s[1]}"/>`+(v?text(X(i)+j*16+7,Y(v)-3,v):'')});b+=text(X(i)+23,196,day)});
const f=R.nb_funnel;
$('nb').innerHTML=svg(202,b)+`<table><tr><th>Hoạt động từ 17/11</th><th>Mở sổ</th><th>Viết ≥1 ý</th><th>Được nhận xét</th><th>Nhờ nhận xét lại</th></tr><tr><td>${f.active_since}</td><td>${f.opened}</td><td>${f.wrote}</td><td>${f.reviewed}</td><td>${f.rewrote}</td></tr></table>`;
$('nbnote').innerHTML='Số người mỗi ngày: <span style="color:#7f94b5">■ mở sổ</span> · <span style="color:#2f5f9e">■ viết</span> · <span style="color:#d9822b">■ viết lại sau nhận xét</span>'}
// segments
{const S=R.seg,q=x=>`${p(x)} <span class="sub">(${n(x)})</span>`,v=x=>String(x).replace('.',',');
$('segnote').innerHTML='Chia người hoạt động (n = '+R.active+'). <b>Ghé qua</b>: ≤ 2 ngày có hoạt động. <b>Học chủ động</b>: ≥ 5 ngày VÀ (≥ 10 tin tự viết HOẶC ≥ 2 ý trong sổ). <b>Học đều</b>: còn lại (≥ 3 ngày). Cột in nghiêng dùng để chia nhóm nên không dùng để kết luận nhóm khác nhau.';
$('seg').innerHTML=`<table><tr><th style="text-align:left">Nhóm</th><th>Số người (% người hoạt động)</th><th><i>Trung vị số ngày</i></th><th>Video: cặp đã mở xem hết</th><th>Video: trung vị số video xem hết</th><th><i>Có ≥ 1 tin tự viết</i></th><th>Tin do nút điền / mọi tin</th><th>Đáp lời bạn học AI (từ 07/10)</th><th>Sổ: mở (hoạt động từ 17/11)</th><th><i>Sổ: viết ≥ 1 ý</i></th></tr>`+
S.rows.map(r=>`<tr><td style="text-align:left"><b>${r.seg}</b></td><td>${q(r.n)}</td><td>${v(r.med_days)}</td><td>${q(r.pairs_done)}</td><td>${v(r.med_done)}</td><td>${q(r.any_own)}</td><td>${q(r.btn_share)}</td><td>${q(r.reply)}</td><td>${q(r.nb_open)}</td><td>${q(r.nb_write)}</td></tr>`).join('')+'</table>';
$('segsens').textContent='Đổi ngưỡng Học chủ động (ngày, tin tự viết, ý sổ → số người): '+S.sens.map(s=>`${s[0]}/${s[1]}/${s[2]==99?'không tính sổ':s[2]} → ${s[3]}`).join(' · ')+'. Nhóm lớp của Học chủ động: '+Object.entries(S.pro_groups).map(e=>e[0]+' '+e[1]).join(', ')+'.'}
</script></html>"""

(ROOT / "work" / "dashboard" / "dashboard.html").write_text(HTML.replace("__DATA__", json.dumps(R, ensure_ascii=False)), encoding="utf-8")

if __name__ == "__main__":
    skip = {"dropoff", "scatter", "nb_daily", "weeks"}
    for k in R:
        if k not in skip:
            print(f"{k:24} lọc={R[k]}   không lọc={RAW[k]}")
    print("weeks"); [print(" ", w) for w in R["weeks"]]
    print("dropoff", R["dropoff"])
    print("nb_daily", R["nb_daily"])
    if "--check" in sys.argv:
        print("HAND", hand_check_sample())
    ids = set(learners[learners.nhom_lop.isin(EXCLUDE)].ma_hv)
    print("excluded accounts", len(ids), "msgs", C.ma_hv.isin(ids).sum(), "video events", V.ma_hv.isin(ids).sum())
    print("unknown group msgs", C.ma_hv.isin(set(learners[learners.nhom_lop == "(không ghi)"].ma_hv)).sum())
