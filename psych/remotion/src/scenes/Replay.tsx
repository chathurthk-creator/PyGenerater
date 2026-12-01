import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../brand';
import {blink, breath, ease, idle, lerp, ramp, rnd, talk} from '../lib/anim';
import {EXPR, Expr, mixExpr} from '../characters/Head';
import {ASHA, AshaBack, AshaHead, Hand, KABIR, KabirHead, OUTFIT, Torso} from '../characters/Cast';
import {Grain, Paper, Vignette} from '../fx/Fx';
import tl from '../../public/the-replay/timeline.json';

const B = tl.beats;
type Sent = {text: string; s: number; e: number};

/** expression timeline: [[time, name], …] → blended expression at t (0.35 s cross-fades) */
const exprAt = (t: number, keys: [number, string][]): Expr => {
  let cur = EXPR[keys[0][1]];
  for (let i = 1; i < keys.length; i++) {
    const [at, name] = keys[i];
    if (t >= at) cur = mixExpr(cur, EXPR[name], ramp(t, at, at + 0.35));
  }
  return cur;
};

/* ═══════════════════════════════ 1 · BEDROOM, 1:58 a.m. ═══════════════════════════════ */
const Bedroom: React.FC<{t: number}> = ({t}) => {
  const br = breath(t, 0.22);
  const e = exprAt(t, [[0, 'neutral'], [4.3, 'soft'], [6.0, 'neutral'], [6.86, 'worry']]);
  const gazeUp: Expr = {...e, gaze: [0.6 + (t > 6.9 ? -0.6 : 0), t > 6.9 ? 0.2 : -0.3]};
  const phoneGlow = 0.85 + 0.15 * Math.sin(t * 1.7);
  return (
    <svg width={1920} height={1080} viewBox="0 0 1920 1080">
      <g transform="translate(720,470) scale(1.5) translate(-720,-470)">
      <defs>
        <linearGradient id="bwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1A2740" /><stop offset="1" stopColor="#0E1727" /></linearGradient>
        <linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0B1426" /><stop offset="1" stopColor="#223554" /></linearGradient>
        <radialGradient id="phone" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor={C.phone} stopOpacity={0.55} /><stop offset="1" stopColor={C.phone} stopOpacity={0} /></radialGradient>
        <radialGradient id="clockg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor={C.lamp} stopOpacity={0.5} /><stop offset="1" stopColor={C.lamp} stopOpacity={0} /></radialGradient>
        <linearGradient id="spill" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#9DB2D1" stopOpacity={0.22} /><stop offset="1" stopColor="#9DB2D1" stopOpacity={0} /></linearGradient>
      </defs>
      <rect width={1920} height={1080} fill="url(#bwall)" />
      {/* window, city at night */}
      <rect x={1380} y={140} width={360} height={430} fill="#0A1120" />
      <rect x={1396} y={156} width={328} height={398} fill="url(#bsky)" />
      {[[1400, 430, 70, 124], [1478, 380, 60, 174], [1546, 455, 90, 99], [1640, 400, 84, 154]].map(([x, y, w, h], i) => (
        <g key={i}><rect x={x} y={y} width={w} height={h} fill="#0D1628" />
          {Array.from({length: 5}).map((_, j) => rnd(i * 7 + j) > 0.55 &&
            <rect key={j} x={x + 10 + (j % 3) * 18} y={y + 16 + Math.floor(j / 3) * 26} width={8} height={10} fill={C.lamp} opacity={0.55} />)}
        </g>))}
      <rect x={1556} y={156} width={8} height={398} fill="#0A1120" /><rect x={1396} y={350} width={328} height={8} fill="#0A1120" />
      <path d="M 1350,120 C 1380,300 1360,460 1385,600 L 1440,600 C 1420,420 1445,260 1420,120 Z" fill="#283550" />
      <path d="M 1380,600 L 1720,600 L 980,1080 L 560,1080 Z" fill="url(#spill)" />
      {/* the framed print on the wall: the doorway into the memory */}
      <rect x={760} y={170} width={360} height={240} fill="#262C3B" />
      <rect x={776} y={186} width={328} height={208} fill="#3B4458" />
      <rect x={796} y={206} width={288} height={168} fill="#2C3E5C" />
      <path d="M 796,320 C 860,300 930,318 1000,302 C 1040,294 1070,300 1084,298 L 1084,374 L 796,374 Z" fill="#22324D" />
      <circle cx={1020} cy={250} r={14} fill="#55627D" />
      {/* bedside table, clock 1:58 */}
      <rect x={140} y={600} width={150} height={200} fill="#1C1A1C" />
      <rect x={160} y={560} width={110} height={44} rx={8} fill="#121014" />
      <ellipse cx={215} cy={582} rx={120} ry={60} fill="url(#clockg)" />
      <text x={215} y={594} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={30} fill={C.lamp} opacity={0.9}>1:58</text>
      {/* bed */}
      <rect x={292} y={420} width={40} height={380} rx={12} fill="#2A2320" />
      <rect x={260} y={650} width={1290} height={130} fill="#2E2A36" />
      <path d="M 300,592 C 300,560 330,548 380,548 L 560,552 C 600,556 612,580 606,610 C 600,640 580,652 540,652 L 340,650 C 312,650 300,628 300,592 Z" fill="#B9AE9A" />
      <path d="M 320,630 C 400,640 520,642 600,628" stroke="#8E8473" strokeWidth={6} fill="none" opacity={0.5} />
      {/* Asha lying on her back, face turned up, hair spread on the pillow */}
      <g transform={`translate(${452 + idle(t, 2).dx},${588}) rotate(${-80 + idle(t, 2).rot * 0.5}) scale(1.42)`}>
        <AshaHead uid="bed" e={gazeUp} blink={blink(t, 3)} light="left" shade={0.5} spread />
      </g>
      {/* blanket (breathing) */}
      <path d={`M 470,${676 - br * 5} C 620,${640 - br * 7} 900,${650 - br * 4} 1180,${648 - br * 2} C 1320,646 1440,660 1520,672 L 1540,790 L 470,790 Z`} fill="#4A4562" />
      <path d={`M 520,${690 - br * 4} C 700,${672 - br * 5} 980,${676 - br * 3} 1260,${674 - br}`} stroke="#5C5777" strokeWidth={8} fill="none" opacity={0.6} />
      <path d={`M 760,${700 - br * 3} C 860,740 940,744 1060,732`} stroke="#3A3650" strokeWidth={6} fill="none" opacity={0.7} />
      {/* arm out of the blanket, phone held above her chest */}
      <path d={`M 560,${666 - br * 4} C 600,640 640,600 650,560 L 678,566 C 672,606 640,650 600,${684 - br * 3} Z`} fill={OUTFIT.ashaNight.main} />
      <g transform="translate(664,540) rotate(-28)">
        <rect x={-22} y={-44} width={44} height={84} rx={7} fill="#15161C" />
        <rect x={-18} y={-39} width={36} height={72} rx={4} fill={C.phone} opacity={0.18 * phoneGlow} />
      </g>
      <Hand look={ASHA} x={666} y={566} r={-110} s={1.3} />
      <ellipse cx={560} cy={540} rx={190} ry={150} fill="url(#phone)" opacity={phoneGlow} />
      </g>
    </svg>
  );
};

/* ═══════════════════════════════ the café memory (screen-space 1280×720) ═══════════════════════════════ */
const CafeClip: React.FC<{lt: number; cold: number}> = ({lt, cold}) => {
  const ashaTalk = talk(lt, 0.15, 1.55, 3);
  const kabE = cold > 0.5
    ? mixExpr(EXPR.neutral, EXPR.cold, ramp(cold, 0.5, 1))
    : exprAt(lt, [[0, 'soft'], [1.35, 'laugh'], [2.3, 'smile']]);
  const ashE = {...exprAt(lt, [[0, 'soft'], [1.5, 'smile']]), open: ashaTalk * 0.55, gaze: [0.8, 0] as [number, number]};
  const laughBob = cold > 0.5 ? 0 : Math.max(0, Math.sin((lt - 1.35) * 18)) * (lt > 1.35 && lt < 2.3 ? 2.5 : 0);
  const steam = (x: number) => (
    <path d={`M ${x},420 C ${x - 8},${400 - (lt * 20) % 20} ${x + 8},${380 - (lt * 20) % 20} ${x},${360 - (lt * 20) % 20}`}
          stroke="#F3E6CF" strokeWidth={3} fill="none" opacity={0.25} />);
  return (
    <g>
      <defs>
        <linearGradient id="cwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#4A2F24" /><stop offset="1" stopColor="#6B4532" /></linearGradient>
        <radialGradient id="cglow" cx="0.5" cy="0.15" r="0.75"><stop offset="0" stopColor={C.lampSoft} stopOpacity={0.55} /><stop offset="1" stopColor={C.lamp} stopOpacity={0} /></radialGradient>
        <filter id="bok"><feGaussianBlur stdDeviation="6" /></filter>
      </defs>
      <rect width={1280} height={720} fill="url(#cwall)" />
      <rect x={760} y={70} width={440} height={300} fill="#2A2B3A" />
      <g filter="url(#bok)">{Array.from({length: 9}).map((_, i) => <circle key={i} cx={790 + rnd(i) * 380} cy={110 + rnd(i + 9) * 230} r={10 + rnd(i + 3) * 12} fill={C.lamp} opacity={0.5} />)}</g>
      <rect x={760} y={70} width={440} height={300} fill="none" stroke="#2B1E18" strokeWidth={14} />
      <rect x={90} y={120} width={300} height={10} fill="#3B271E" /><rect x={90} y={210} width={300} height={10} fill="#3B271E" />
      {[0, 1, 2, 3].map(i => <rect key={i} x={110 + i * 64} y={80} width={40} height={40} rx={4} fill={['#7A5A3A', '#8E6B4A', '#5E6E5A', '#7C4E3C'][i]} />)}
      <path d="M 640,0 L 640,40" stroke="#2B1E18" strokeWidth={4} /><path d="M 600,40 L 680,40 L 664,70 L 616,70 Z" fill="#2B1E18" />
      <rect width={1280} height={720} fill="url(#cglow)" />
      {/* Asha (left, facing right) */}
      <g transform={`translate(380,${300 + breath(lt, 0.3) * 1.5}) scale(1.75)`}>
        <Torso o={OUTFIT.ashaCafe} breath={breath(lt, 0.3) * 1.5} />
        <AshaHead uid="cafeA" e={ashE} blink={blink(lt, 5)} light="right" shade={0.3} />
      </g>
      {/* Kabir (right, facing left) */}
      <g transform={`translate(900,${302 - laughBob}) scale(-1.75,1.75)`}>
        <Torso o={OUTFIT.kabirCafe} breath={breath(lt, 0.27) * 1.5} />
        <g transform={`rotate(${cold > 0.5 ? 0 : (lt > 1.35 && lt < 2.3 ? -5 : 0)})`}>
          <KabirHead uid="cafeK" e={kabE} blink={blink(lt + 0.7, 8)} light="left" shade={0.3} />
        </g>
      </g>
      {/* table, mugs, hands */}
      <rect x={0} y={560} width={1280} height={160} fill="#5A3A28" />
      <rect x={0} y={560} width={1280} height={10} fill="#8A5E40" />
      <rect x={470} y={505} width={56} height={60} rx={8} fill="#EFE3CC" /><path d="M 526,520 C 548,520 548,548 526,548" stroke="#EFE3CC" strokeWidth={7} fill="none" />
      <rect x={760} y={505} width={56} height={60} rx={8} fill="#D9CBB2" /><path d="M 760,520 C 738,520 738,548 760,548" stroke="#D9CBB2" strokeWidth={7} fill="none" />
      {steam(498)}{steam(788)}
      <Hand look={ASHA} x={462} y={548} r={10} s={1.6} />
      <g transform="translate(826,548) scale(-1,1)"><Hand look={KABIR} x={0} y={0} r={10} s={1.6} /></g>
    </g>
  );
};

/* ═══════════════════════════════ 2 · THE PRIVATE CINEMA ═══════════════════════════════ */
const clipLocal = (t: number) => {
  // returns [local time in the memory, rewinding 0..1, cold 0..1]
  const len = B.rewind1 - B.clip1;
  if (t < B.clip1) return [0, 0, 0];
  if (t < B.rewind1) return [t - B.clip1, 0, 0];
  if (t < B.clip2) return [len * (1 - ramp(t, B.rewind1, B.clip2, x => x)), 1, 0];
  if (t < B.rewind2) return [t - B.clip2, 0, 0];
  if (t < B.clip3_cold) return [(B.rewind2 - B.clip2) * (1 - ramp(t, B.rewind2, B.clip3_cold, x => x)), 1, 0];
  const lt = Math.min(t, B.freeze) - B.clip3_cold;
  return [lt, 0, ramp(t, B.clip3_cold, B.clip3_cold + 0.9)];
};

const Cinema: React.FC<{t: number}> = ({t}) => {
  const [lt, rew, coldK] = clipLocal(t);
  const cold = 0.5 + coldK * 0.5 > 0.5 ? 0.5 + coldK * 0.5 : 0;
  const flicker = 0.93 + 0.07 * rnd(Math.floor(t * 24));
  const jitter = rew ? (rnd(Math.floor(t * 30)) - 0.5) * 18 : 0;
  const k = coldK;
  const desat = 1 - 0.65 * k;      // colour saturation of the memory
  const glow = k ? '#7C8BA6' : C.lamp;
  return (
    <svg width={1920} height={1080} viewBox="0 0 1920 1080">
      <defs>
        <filter id="memf"><feColorMatrix type="saturate" values={`${desat}`} />
          <feColorMatrix type="matrix" values={`${1 - 0.12 * k} 0 0 0 0  0 ${1 - 0.05 * k} 0 0 0  0 0 ${1 + 0.12 * k} 0 0  0 0 0 1 0`} /></filter>
        <radialGradient id="scrglow" cx="0.5" cy="0.4" r="0.6"><stop offset="0" stopColor={glow} stopOpacity={0.28 * flicker} /><stop offset="1" stopColor={glow} stopOpacity={0} /></radialGradient>
        <linearGradient id="beam" x1="0.5" y1="1" x2="0.5" y2="0"><stop offset="0" stopColor="#FFF3DC" stopOpacity={0} /><stop offset="1" stopColor="#FFF3DC" stopOpacity={0.12} /></linearGradient>
        <clipPath id="scr"><rect x={320} y={80} width={1280} height={720} /></clipPath>
        <pattern id="scan" width={4} height={6} patternUnits="userSpaceOnUse"><rect width={4} height={2} fill="#FFFFFF" opacity={0.18} /></pattern>
      </defs>
      <rect width={1920} height={1080} fill={C.deep} />
      <rect width={1920} height={1080} fill="url(#scrglow)" />
      <g clipPath="url(#scr)">
        <g transform={`translate(${320 + jitter},80)`} filter="url(#memf)" opacity={flicker}>
          <g transform={k ? `translate(${k * (640 - 900 * (1 + 0.7 * k))},${k * (340 - 300 * (1 + 0.7 * k))}) scale(${1 + 0.7 * k})` : undefined}><CafeClip lt={lt} cold={cold} /></g>
        </g>
        {k > 0 && <rect x={320} y={80} width={1280} height={720} fill="#0B1424" opacity={0.25 * k} />}
        {rew > 0 && <>
          <rect x={320} y={80} width={1280} height={720} fill="url(#scan)" />
          <g transform="translate(1500,130)" fill={C.paper} opacity={0.85}><path d="M 0,0 L -26,16 L 0,32 Z" /><path d="M 28,0 L 2,16 L 28,32 Z" /></g>
        </>}
        {/* the line she keeps hearing, shown inside the memory */}
        {lt > 0.15 && lt < 1.9 && (
          <text x={960} y={760} textAnchor="middle" fontFamily={FONT} fontWeight={300} fontSize={36} fill={C.paper}
                opacity={Math.min(1, (lt - 0.15) / 0.2, (1.9 - lt) / 0.2) * 0.92} fontStyle="italic">
            “Honestly, I'm terrible at this kind of thing.”
          </text>)}
      </g>
      <rect x={320} y={80} width={1280} height={720} fill="none" stroke="#0A0F1A" strokeWidth={6} />
      {/* projector beam and dust */}
      {Array.from({length: 28}).map((_, i) => (
        <circle key={i} cx={420 + rnd(i) * 1080 + Math.sin(t * 0.4 + i) * 12} cy={120 + ((rnd(i + 40) * 900 + t * (6 + rnd(i) * 6)) % 900)}
                r={1 + rnd(i + 2) * 1.6} fill="#FFF3DC" opacity={0.12 + rnd(i + 5) * 0.15} />))}
      {/* empty seats, and Asha alone in the second row */}
      {[0, 1, 2].map(row => (
        <g key={row}>
          {Array.from({length: 9}).map((_, i) => {
            const x = 90 + i * 220 + (row % 2) * 110, y = 860 + row * 85, w = 170;
            if (row === 1 && i === 1) return null;
            return <g key={i}><rect x={x} y={y} width={w} height={130} rx={26} fill={row === 2 ? '#0C111C' : '#141B2B'} />
              <path d={`M ${x + 14},${y + 6} Q ${x + w / 2},${y - 6} ${x + w - 14},${y + 6}`} stroke={glow} strokeWidth={3} fill="none" opacity={0.25 * flicker} /></g>;
          })}
          {row === 1 && <g transform="translate(400,900) scale(1.25)"><AshaBack rim={glow} glow={flicker} /></g>}
        </g>))}
    </svg>
  );
};

/* ═══════════════════════════════ 3 · FREEZE, SIGNAL LINE, AND 4 · THE TWO BARS ═══════════════════════════════ */
const Signal: React.FC<{t: number}> = ({t}) => {
  const draw = ramp(t, B.signal_draw, B.signal_draw + 0.9);
  const toBase = ramp(t, B.bars - 0.45, B.bars + 0.25);
  const y = lerp(540, 790, toBase);
  const cinemaFade = 1 - ramp(t, B.bars - 0.5, B.bars);
  const barK = ramp(t, B.bars + 0.1, B.bars + 1.1);
  const themK = ramp(t, B.bars + 0.6, B.bars + 1.6);
  const h1 = 430 * barK, h2 = lerp(430, 46, themK) * barK;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{background: C.night}}><Paper opacity={0.25} /></AbsoluteFill>
      <AbsoluteFill style={{opacity: cinemaFade, filter: `saturate(${1 - 0.6 * ramp(t, B.freeze, B.freeze + 0.4)}) brightness(${1 - 0.35 * ramp(t, B.freeze, B.freeze + 0.4)})`}}>
        <Cinema t={Math.min(t, B.freeze)} />
      </AbsoluteFill>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{position: 'absolute'}}>
        <defs><filter id="glowf" x="-10%" y="-200%" width="120%" height="500%"><feGaussianBlur stdDeviation="7" /></filter></defs>
        <line x1={0} y1={y} x2={1920 * draw} y2={y} stroke={C.signal} strokeWidth={10} filter="url(#glowf)" opacity={0.85} />
        <line x1={0} y1={y} x2={1920 * draw} y2={y} stroke="#CFE8FF" strokeWidth={3} />
        {draw > 0 && draw < 1 && <circle cx={1920 * draw} cy={y} r={9} fill="#E8F4FF" filter="url(#glowf)" />}
        {barK > 0 && <g>
          <rect x={600} y={y - h1} width={240} height={h1} rx={6} fill={C.lamp} opacity={0.92} />
          <rect x={1080} y={y - h2} width={240} height={h2} rx={6} fill={C.signal} opacity={0.92} />
          <text x={720} y={y + 56} textAnchor="middle" fontFamily={FONT} fontWeight={500} fontSize={34} fill={C.paper} opacity={barK}>How big it feels to you</text>
          <text x={1200} y={y + 56} textAnchor="middle" fontFamily={FONT} fontWeight={500} fontSize={34} fill={C.paper} opacity={themK}>How big it is to them</text>
        </g>}
      </svg>
    </AbsoluteFill>
  );
};

/* ═══════════════════════════════ 5 · KABIR'S KITCHEN, same hour ═══════════════════════════════ */
const Kitchen: React.FC<{t: number}> = ({t}) => {
  const lt = t - B.kitchen;
  const e = exprAt(t, [[B.kitchen, 'soft'], [B.message - 1.4, 'smile'], [B.message + 0.6, 'soft']]);
  const look: Expr = {...e, gaze: [0.5, 0.7]};
  const typing = t > B.message - 1.6 && t < B.message ? Math.sin(t * 40) * 1.5 : 0;
  const msg = ramp(t, B.message, B.message + 0.35);
  const water = (i: number) => <rect key={i} x={348 + Math.sin(t * 30 + i) * 1.5} y={630 + ((t * 300 + i * 23) % 120)} width={3} height={14} fill="#CFE0EE" opacity={0.45} />;
  return (
    <svg width={1920} height={1080} viewBox="0 0 1920 1080">
      <defs>
        <linearGradient id="kwall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#3D2B22" /><stop offset="1" stopColor="#24202A" /></linearGradient>
        <radialGradient id="pend" cx="0.42" cy="0.18" r="0.55"><stop offset="0" stopColor={C.lampSoft} stopOpacity={0.6} /><stop offset="1" stopColor={C.lamp} stopOpacity={0} /></radialGradient>
        <linearGradient id="ksky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0B1426" /><stop offset="1" stopColor="#1F3150" /></linearGradient>
      </defs>
      <rect width={1920} height={1080} fill="url(#kwall)" />
      <rect x={1330} y={170} width={420} height={360} fill="#141018" /><rect x={1344} y={184} width={392} height={332} fill="url(#ksky)" />
      {[0, 1, 2, 3, 4, 5].map(i => <rect key={i} x={1360 + i * 62} y={360 + (i % 3) * 30} width={48} height={160} fill="#0D1628" />)}
      {Array.from({length: 10}).map((_, i) => rnd(i + 70) > 0.4 && <rect key={i} x={1370 + rnd(i + 3) * 340} y={380 + rnd(i + 8) * 110} width={7} height={9} fill={C.lamp} opacity={0.6} />)}
      <rect x={1536} y={184} width={8} height={332} fill="#141018" />
      {/* shelves and pendant */}
      <rect x={120} y={260} width={420} height={12} fill="#2A1E19" />
      {[0, 1, 2, 3, 4].map(i => <rect key={i} x={140 + i * 78} y={210} width={46} height={50} rx={6} fill={['#D9CBB2', '#8E6B4A', '#5E6E5A', '#C9B79A', '#7C4E3C'][i]} />)}
      <path d="M 800,0 L 800,120" stroke="#1A1412" strokeWidth={4} /><path d="M 740,120 L 860,120 L 838,170 L 762,170 Z" fill="#1A1412" />
      <ellipse cx={800} cy={176} rx={36} ry={8} fill={C.lampSoft} />
      <rect width={1920} height={1080} fill="url(#pend)" />
      {/* Kabir behind the counter, facing left, looking at his phone */}
      <g transform={`translate(${1010 + idle(t, 4).dx},${430 + breath(t, 0.24) * 2}) scale(-2.25,2.25)`}>
        <Torso o={OUTFIT.kabirHome} breath={breath(t, 0.24) * 1.6} />
        <g transform={`rotate(${15 + idle(t, 4).rot})`}><KabirHead uid="kit" e={look} blink={blink(lt, 11)} light="right" shade={0.4} /></g>
        <path d="M 30,78 C 52,92 66,116 70,140 L 54,146 C 50,124 40,104 22,92 Z" fill={OUTFIT.kabirHome.trim} />
        <g transform={`translate(${62},${126 + typing * 0.3}) rotate(-12)`}>
          <rect x={-12} y={-24} width={24} height={44} rx={4} fill="#15161C" />
          <rect x={-10} y={-21} width={20} height={38} rx={3} fill={C.phone} opacity={0.35} />
        </g>
        <Hand look={KABIR} x={58} y={140} r={-20} s={1} />
      </g>
      {/* counter, sink, tap, dish rack */}
      <rect x={0} y={780} width={1920} height={300} fill="#2B2730" />
      <rect x={0} y={770} width={1920} height={18} fill="#4A4350" />
      <path d="M 280,770 L 280,610 Q 280,575 315,575 Q 350,575 350,610 L 350,625" stroke="#8C8C96" strokeWidth={10} fill="none" strokeLinecap="round" />
      {lt < 2.6 && Array.from({length: 4}).map((_, i) => water(i))}
      <rect x={200} y={760} width={260} height={24} rx={6} fill="#1E1B22" />
      <g transform="translate(520,690)"><rect width={150} height={80} fill="none" stroke="#5A5560" strokeWidth={5} />
        <rect x={20} y={-30} width={48} height={56} rx={7} fill="#EFE3CC" /><rect x={82} y={-24} width={44} height={50} rx={7} fill="#D9CBB2" /></g>
      {/* the message (shown as text: no voice-note recording yet) */}
      {msg > 0 && <g opacity={msg} transform={`translate(1130,${420 - msg * 12})`}>
        <rect width={560} height={140} rx={26} fill={C.paper} />
        <path d="M 30,140 L 10,172 L 70,140 Z" fill={C.paper} />
        <text x={32} y={60} fontFamily={FONT} fontWeight={500} fontSize={30} fill={C.ink}>That was really fun tonight.</text>
        <text x={32} y={102} fontFamily={FONT} fontWeight={500} fontSize={30} fill={C.ink}>Let's do it again soon.</text>
        <text x={528} y={126} textAnchor="end" fontFamily={FONT} fontSize={18} fill={C.slate}>✓✓</text>
      </g>}
    </svg>
  );
};

/* ═══════════════════════════════ subtitles ═══════════════════════════════ */
const Subtitles: React.FC<{t: number}> = ({t}) => {
  const s = (tl.sentences as Sent[]).find(x => t >= x.s - 0.05 && t <= x.e + 0.3);
  if (!s) return null;
  const a = Math.min(1, (t - s.s + 0.05) / 0.12, (s.e + 0.3 - t) / 0.15);
  return (
    <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 70}}>
      <div style={{opacity: a, fontFamily: FONT, fontWeight: 500, fontSize: 44, lineHeight: 1.25, color: C.paper, textAlign: 'center',
        background: 'rgba(10,16,30,0.55)', padding: '10px 26px', borderRadius: 12, maxWidth: 1300}}>{s.text}</div>
    </AbsoluteFill>
  );
};

/* ═══════════════════════════════ the edit ═══════════════════════════════ */
export const TheReplay: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  // camera: slow push in the bedroom, then into the framed print, then out to reveal the cinema
  const push = ramp(t, 0, B.cinema_in, x => x);
  const into = ramp(t, B.cinema_in - 0.25, B.cinema_in + 0.45, ease);
  const bedCam = `translate(${-lerp(0, 940, into) * 0 }px,0) scale(${1 + push * 0.06 + into * 3.6})`;
  const reveal = ramp(t, B.cinema_in + 0.2, B.cinema_in + 1.6);
  const obsess = ramp(t, B.clip3_cold, B.freeze, x => x);
  const cinCam = `scale(${lerp(1.85, 1, reveal) + obsess * 0.1})`;
  const bedOpacity = 1 - ramp(t, B.cinema_in + 0.15, B.cinema_in + 0.5);
  const scene = t < B.freeze ? 'room' : t < B.kitchen ? 'signal' : 'kitchen';
  const kitchenIn = ramp(t, B.kitchen, B.kitchen + 0.35);
  const end = ramp(t, B.end_fade, B.end_fade + 0.45);
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <Audio src={staticFile('the-replay/mix.wav')} />
      {scene === 'room' && <>
        {t >= B.cinema_in - 0.1 && <AbsoluteFill style={{transform: cinCam, transformOrigin: '960px 440px'}}><Cinema t={t} /></AbsoluteFill>}
        {bedOpacity > 0 && <AbsoluteFill style={{opacity: bedOpacity, transform: bedCam, transformOrigin: '940px 290px'}}><Bedroom t={t} /></AbsoluteFill>}
      </>}
      {scene === 'signal' && <Signal t={t} />}
      {scene === 'kitchen' && <>
        <AbsoluteFill style={{opacity: 1 - kitchenIn}}><Signal t={t} /></AbsoluteFill>
        <AbsoluteFill style={{opacity: kitchenIn, transform: `scale(${1.04 - 0.04 * ramp(t, B.kitchen, B.end_fade, x => x)})`}}><Kitchen t={t} /></AbsoluteFill>
      </>}
      <Vignette strength={0.5} />
      <Grain opacity={0.08} />
      <Subtitles t={t} />
      {end > 0 && <AbsoluteFill style={{background: '#05080F', opacity: end, justifyContent: 'center', alignItems: 'center'}}>
        <img src={staticFile('brand/cs_vault_emblem.png')} style={{height: 120, opacity: ramp(t, B.end_fade + 0.3, B.end_fade + 0.6)}} />
        <div style={{fontFamily: FONT, fontWeight: 300, fontSize: 30, letterSpacing: 6, color: C.paperDim, marginTop: 20,
          opacity: ramp(t, B.end_fade + 0.35, B.end_fade + 0.7)}}>INSIDE THE QUIET MIND</div>
      </AbsoluteFill>}
    </AbsoluteFill>
  );
};
