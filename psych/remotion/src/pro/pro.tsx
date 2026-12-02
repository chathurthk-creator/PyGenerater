/**
 * CS Vault character system v3 ("pro"): anatomically shaped, view-specific characters with two render finishes.
 *
 *   mode 'A' — polished dimensional cartoon: no ink outlines, soft rounded shading + highlights on every part
 *   mode 'B' — illustrated 2D cartoon: warm ink outlines with weight, crisp layered cel shading
 *
 * Same skeleton, same parts, same expressions for both modes. Views: front, q (¾, facing right), side (profile,
 * facing right), back. Limbs are tapered shapes between joints (shoulder/elbow/wrist, hip/knee/ankle), so any pose,
 * walk or sit is a set of angles — the reusable-parts model of a professional cut-out rig.
 */
import React from 'react';

export type Mode = 'A' | 'B';
export type View = 'front' | 'q' | 'side' | 'back';
export const INK = '#2C1E19';

/* ── shading filters (defined once per SVG) ── */
export const ProDefs: React.FC = () => (
  <defs>
    {/* A: soft inner shadow (lower-right) + soft inner highlight (upper-left) = rounded, dimensional forms */}
    <filter id="shadeA" x="-15%" y="-15%" width="130%" height="130%" colorInterpolationFilters="sRGB">
      <feGaussianBlur in="SourceAlpha" stdDeviation="7" result="b" />
      <feOffset in="b" dx="-9" dy="-6" result="o1" />
      <feComposite in="SourceAlpha" in2="o1" operator="out" result="e1" />
      <feFlood floodColor="#3A170C" floodOpacity="0.34" /><feComposite in2="e1" operator="in" result="sh" />
      <feOffset in="b" dx="6" dy="5" result="o2" />
      <feComposite in="SourceAlpha" in2="o2" operator="out" result="e2" />
      <feFlood floodColor="#FFF4E2" floodOpacity="0.28" /><feComposite in2="e2" operator="in" result="hl" />
      <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="sh" /><feMergeNode in="hl" /></feMerge>
      <feComposite in2="SourceAlpha" operator="in" />
    </filter>
    {/* B: the same light, but posterised into one crisp cel-shadow tone */}
    <filter id="shadeB" x="-15%" y="-15%" width="130%" height="130%" colorInterpolationFilters="sRGB">
      <feGaussianBlur in="SourceAlpha" stdDeviation="5" result="b" />
      <feOffset in="b" dx="-10" dy="-7" result="o1" />
      <feComposite in="SourceAlpha" in2="o1" operator="out" result="e1" />
      <feComponentTransfer in="e1" result="e1c"><feFuncA type="discrete" tableValues="0 0 1 1" /></feComponentTransfer>
      <feFlood floodColor="#3A170C" floodOpacity="0.3" /><feComposite in2="e1c" operator="in" result="sh" />
      <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="sh" /></feMerge>
      <feComposite in2="SourceAlpha" operator="in" />
    </filter>
    <radialGradient id="irisA" cx="0.45" cy="0.35" r="0.65"><stop offset="0" stopColor="#8A5A34" /><stop offset="0.7" stopColor="#4A2A16" /><stop offset="1" stopColor="#24130A" /></radialGradient>
    <radialGradient id="irisK" cx="0.45" cy="0.35" r="0.65"><stop offset="0" stopColor="#6E4728" /><stop offset="0.7" stopColor="#3A2010" /><stop offset="1" stopColor="#1C0F07" /></radialGradient>
  </defs>
);

/* ── character definitions ── */
export type Char = {
  id: 'asha' | 'kabir';
  skin: string; skinSh: string; skinHi: string; lip: string; lipHi: string; hair: string; hairHi: string; brow: string;
  top: string; topSh: string; trim: string; pants: string; pantsSh: string; shoe: string; shoeSole: string; iris: string;
  headScale: number; torso: number; sw: number; hw: number; waist: number; thigh: number; shin: number; upper: number; fore: number;
  wThigh: number; wKnee: number; wAnkle: number; wArm: number; wElbow: number; wWrist: number;
};
export const ASHA: Char = {
  id: 'asha', skin: '#C88B62', skinSh: '#A26B47', skinHi: '#E0A984', lip: '#9A4A3E', lipHi: '#C06A5C', hair: '#24160F', hairHi: '#5E3B2A', brow: '#2A1A12',
  top: '#D9A33E', topSh: '#B5832A', trim: '#8C3B2C', pants: '#33476C', pantsSh: '#263655', shoe: '#9C6A45', shoeSole: '#5A3A24', iris: 'url(#irisA)',
  headScale: 0.86, torso: 188, sw: 102, hw: 92, waist: 74, thigh: 128, shin: 124, upper: 88, fore: 80,
  wThigh: 42, wKnee: 27, wAnkle: 19, wArm: 21, wElbow: 16, wWrist: 12,
};
export const KABIR: Char = {
  id: 'kabir', skin: '#A86E46', skinSh: '#83532F', skinHi: '#C48C62', lip: '#7A4232', lipHi: '#995845', hair: '#1B110C', hairHi: '#4A3022', brow: '#1B110C',
  top: '#3D6390', topSh: '#2D4C72', trim: '#F2EDE3', pants: '#C6B18B', pantsSh: '#A8936D', shoe: '#F4F0E8', shoeSole: '#C89A62', iris: 'url(#irisK)',
  headScale: 0.9, torso: 200, sw: 130, hw: 102, waist: 92, thigh: 134, shin: 128, upper: 94, fore: 84,
  wThigh: 48, wKnee: 31, wAnkle: 23, wArm: 27, wElbow: 21, wWrist: 15,
};

/* ── face / expressions ── */
export type Mouth = 'neutral' | 'smile' | 'grin' | 'laugh' | 'worried' | 'o' | 'cringe' | 'side' | 'talkA' | 'talkE' | 'talkO' | 'frown' | 'closed';
export type Expr = {brow: number; tilt: number; asym?: number; lid: number; lower?: number; gaze: [number, number]; mouth: Mouth; blush?: number};
export const EX: Record<string, Expr> = {
  neutral: {brow: 0, tilt: 0, lid: 0.18, gaze: [0, 0], mouth: 'neutral'},
  happy: {brow: 0.25, tilt: 0.1, lid: 0.2, lower: 0.35, gaze: [0, 0], mouth: 'smile'},
  laugh: {brow: 0.45, tilt: 0.3, lid: 0.62, lower: 0.65, gaze: [0, 0.2], mouth: 'laugh'},
  worried: {brow: 0.55, tilt: 1, lid: 0.12, gaze: [0.2, 0.2], mouth: 'worried'},
  embarrassed: {brow: 0.45, tilt: 0.9, lid: 0.35, gaze: [-0.7, 0.5], mouth: 'cringe', blush: 1},
  thinking: {brow: 0.15, tilt: 0, asym: 1, lid: 0.25, gaze: [0.7, -0.7], mouth: 'side'},
  confused: {brow: 0.3, tilt: 0.4, asym: -1, lid: 0.15, gaze: [0.3, -0.2], mouth: 'frown'},
  surprised: {brow: 1, tilt: 0.25, lid: 0, gaze: [0, 0], mouth: 'o'},
  concern: {brow: 0.35, tilt: 0.85, lid: 0.25, gaze: [0, 0.35], mouth: 'frown'},
  talk: {brow: 0.25, tilt: 0.1, lid: 0.18, lower: 0.15, gaze: [0, 0], mouth: 'talkA'},
};

/* ═══════════════ HEADS (canonical: 100 tall, centre between the eyes ≈ (0,0)) ═══════════════ */
const FACE: Record<'asha' | 'kabir', Record<'front' | 'q' | 'side', string>> = {
  asha: {
    front: 'M 0,-52 C 25,-52 41,-37 41,-13 C 42,4 39,18 32,30 C 24,41 12,48 0,48 C -12,48 -24,41 -32,30 C -39,18 -42,4 -41,-13 C -41,-37 -25,-52 0,-52 Z',
    q: 'M -4,-52 C 22,-52 39,-38 40,-17 C 41,-9 39,-4 40,2 C 41,11 39,21 33,31 C 26,41 16,48 5,48 C -9,48 -23,40 -31,28 C -39,15 -41,-1 -40,-16 C -38,-38 -26,-52 -4,-52 Z',
    side: 'M -28,-52 C 2,-58 30,-48 35,-28 C 37,-20 36,-15 35,-11 C 37,-7 39,-2 40,4 L 47,14 C 48,17 45,19 42,19 C 41,21 43,23 44,25 C 44,28 42,29 41,30 C 43,32 43,35 40,37 C 39,40 40,42 40,44 C 40,49 35,52 25,52 C 13,52 1,46 -7,40 C -20,36 -38,20 -44,0 C -50,-24 -46,-46 -28,-52 Z',
  },
  kabir: {
    front: 'M 0,-52 C 26,-52 43,-37 43,-12 C 44,6 42,21 35,32 C 27,43 14,49 0,49 C -14,49 -27,43 -35,32 C -42,21 -44,6 -43,-12 C -43,-37 -26,-52 0,-52 Z',
    q: 'M -4,-52 C 23,-52 41,-38 42,-17 C 43,-9 41,-4 42,2 C 43,12 41,23 35,33 C 28,43 17,49 5,49 C -10,49 -25,41 -33,29 C -41,16 -43,-1 -42,-16 C -40,-38 -27,-52 -4,-52 Z',
    side: 'M -30,-52 C 2,-58 32,-48 37,-28 C 39,-20 38,-15 37,-11 C 39,-7 41,-2 42,4 L 50,15 C 51,18 48,20 44,20 C 43,22 45,24 46,26 C 46,29 44,30 43,31 C 45,33 45,36 42,38 C 41,41 42,44 42,46 C 42,51 37,53 26,53 C 13,53 0,47 -8,41 C -21,37 -40,21 -46,0 C -52,-24 -48,-46 -30,-52 Z',
  },
};

const almond = (x: number, y: number, w: number, h: number, outer: number) => {
  const o = outer * w / 2, i = -outer * w / 2;
  return `M ${x + i},${y + 1} C ${x + i * 0.85},${y - h * 0.95} ${x + o * 0.45},${y - h * 1.05} ${x + o},${y - h * 0.2} C ${x + o * 0.6},${y + h * 0.8} ${x + i * 0.55},${y + h * 0.85} ${x + i},${y + 1} Z`;
};

const Eye: React.FC<{c: Char; x: number; y: number; w: number; h: number; outer: number; e: Expr; blink: number; uid: string; mode: Mode}> =
  ({c, x, y, w, h, outer, e, blink, uid, mode}) => {
    const lid = Math.min(1, e.lid + blink * (1 - e.lid));
    if (lid > 0.88) return <g>
      <path d={`M ${x - w / 2},${y} Q ${x},${y + h * 0.7} ${x + w / 2},${y - h * 0.1}`} stroke={INK} strokeWidth={2.6} fill="none" strokeLinecap="round" />
      {c.id === 'asha' && <path d={`M ${x + outer * w / 2},${y - h * 0.05} l ${outer * 4},-2`} stroke={INK} strokeWidth={2.2} strokeLinecap="round" />}
    </g>;
    const top = y - h + lid * h * 1.9, lower = (e.lower ?? 0) * h * 0.7;
    const gx = x + e.gaze[0] * w * 0.22, gy = y + 1 + e.gaze[1] * h * 0.3;
    const id = `${uid}-${Math.round(x * 10)}`;
    return (
      <g>
        <clipPath id={id}><path d={almond(x, y, w, h, outer)} /></clipPath>
        <path d={almond(x, y, w, h, outer)} fill="#FBF6EE" />
        <g clipPath={`url(#${id})`}>
          <rect x={x - w} y={y - h * 1.2} width={w * 2} height={h * 0.9} fill="#E6D8C6" opacity={0.7} />
          <circle cx={gx} cy={gy} r={h * 0.82} fill={c.iris} />
          <circle cx={gx} cy={gy} r={h * 0.82} fill="none" stroke="#1A0C06" strokeWidth={1.2} opacity={0.6} />
          <circle cx={gx} cy={gy} r={h * 0.38} fill="#120804" />
          <circle cx={gx - h * 0.3} cy={gy - h * 0.32} r={h * 0.22} fill="#FFFFFF" />
          <circle cx={gx + h * 0.3} cy={gy + h * 0.28} r={h * 0.1} fill="#FFFFFF" opacity={0.8} />
          <rect x={x - w} y={y - h * 2} width={w * 2} height={Math.max(0, top - (y - h * 2))} fill={c.skin} />
          <rect x={x - w} y={y + h * 0.85 - lower} width={w * 2} height={h * 2} fill={c.skin} />
        </g>
        {/* upper lid line with weight, outer lashes; lower lash line; crease */}
        <path d={`M ${x - outer * w / 2 * 1.04},${Math.max(top, y - h * 0.55) + 1.5} C ${x - outer * w * 0.2},${top - 2.5} ${x + outer * w * 0.25},${top - 2.5} ${x + outer * w / 2 * 1.06},${Math.max(top + 1, y - h * 0.3)}`}
              stroke={INK} strokeWidth={c.id === 'asha' ? 3.4 : 3} fill="none" strokeLinecap="round" />
        {c.id === 'asha' && <path d={`M ${x + outer * w / 2},${Math.max(top + 1, y - h * 0.3)} l ${outer * 5},-3.5 M ${x + outer * w * 0.36},${top + 0.5} l ${outer * 3},-4`} stroke={INK} strokeWidth={2} strokeLinecap="round" />}
        <path d={`M ${x - outer * w * 0.35},${y + h * 0.78 - lower} Q ${x},${y + h * 0.95 - lower} ${x + outer * w * 0.45},${y + h * 0.5 - lower}`} stroke={c.skinSh} strokeWidth={1.6} fill="none" opacity={0.9} />
        <path d={`M ${x - outer * w * 0.4},${y - h - 3.5} Q ${x},${y - h - 6.5} ${x + outer * w * 0.45},${y - h - 2.5}`} stroke={c.skinSh} strokeWidth={1.6} fill="none" opacity={mode === 'A' ? 0.6 : 0.9} />
      </g>
    );
  };

const Brow: React.FC<{c: Char; x: number; y: number; w: number; inner: number; e: Expr; which: number}> = ({c, x, y, w, inner, e, which}) => {
  const up = e.brow * 5 + (e.asym ?? 0) * which * 4;
  const t = e.tilt * 4.5;
  const ix = x + inner * w / 2, ox = x - inner * w / 2;
  const iy = y - up - t, oy = y - up * 0.7 + t * 0.35;
  const th = c.id === 'asha' ? 3.2 : 4.6;
  const peakX = x - inner * w * 0.15, peakY = Math.min(iy, oy) - (c.id === 'asha' ? 4.5 : 2.5);
  return <path d={`M ${ix},${iy} Q ${peakX},${peakY} ${ox},${oy + 1} Q ${peakX},${peakY + th * 0.9} ${ix},${iy + th} Z`} fill={c.brow} />;
};

const MouthArt: React.FC<{c: Char; x: number; y: number; w: number; m: Mouth; far?: number}> = ({c, x, y, w, m, far = 1}) => {
  const L = x - w / 2, R = x + w / 2 * far;
  const lipT = <path d={`M ${L},${y} C ${L + w * 0.25},${y - 3.5} ${x - 1},${y - 2} ${x},${y - 0.5} C ${x + 1},${y - 2} ${R - w * 0.22 * far},${y - 3.5} ${R},${y} Q ${x},${y + 1} ${L},${y} Z`} fill={c.lip} />;
  const lipB = <g><path d={`M ${L + 2},${y + 0.5} C ${L + w * 0.3},${y + 6.5} ${R - w * 0.3 * far},${y + 6.5} ${R - 2},${y + 0.5} Q ${x},${y + 2} ${L + 2},${y + 0.5} Z`} fill={c.lipHi} />
    <ellipse cx={x + 1} cy={y + 3.3} rx={w * 0.12} ry={1.1} fill="#FFFFFF" opacity={0.35} /></g>;
  const line = (d: string, sw = 2.2) => <path d={d} stroke="#3A1712" strokeWidth={sw} fill="none" strokeLinecap="round" />;
  const open = (h: number, up: number, teeth = true, tongue = false) => {
    const d = `M ${L - 1},${y - up} C ${L + w * 0.2},${y - 3 - up * 0.3} ${R - w * 0.2 * far},${y - 3 - up * 0.3} ${R + 1},${y - up} C ${R - w * 0.15},${y + h} ${L + w * 0.15},${y + h} ${L - 1},${y - up} Z`;
    return <g>
      <path d={d} fill="#4A1A16" />
      <clipPath id={`m-${c.id}-${Math.round(x)}-${m}`}><path d={d} /></clipPath>
      <g clipPath={`url(#m-${c.id}-${Math.round(x)}-${m})`}>
        {teeth && <rect x={L} y={y - 6} width={R - L} height={6.8} fill="#FBF6EE" />}
        {tongue && <ellipse cx={x + 1} cy={y + h - 1} rx={w * 0.28} ry={5} fill="#C55E55" />}
      </g>
      <path d={d} fill="none" stroke={c.lip} strokeWidth={1.8} />
    </g>;
  };
  switch (m) {
    case 'smile': return <g>{line(`M ${L - 2},${y - 3} C ${L + w * 0.3},${y + 5} ${R - w * 0.3 * far},${y + 5} ${R + 2},${y - 3}`, 2.4)}
      <path d={`M ${L + 4},${y + 3} Q ${x},${y + 8} ${R - 4},${y + 3}`} stroke={c.lipHi} strokeWidth={3} fill="none" opacity={0.6} /></g>;
    case 'grin': return open(9, 2);
    case 'laugh': return open(17, 3, true, true);
    case 'talkA': return open(11, 0, true, true);
    case 'talkE': return open(6, 0, true);
    case 'talkO': return <ellipse cx={x} cy={y + 3} rx={w * 0.28} ry={7} fill="#4A1A16" stroke={c.lip} strokeWidth={1.8} />;
    case 'o': return <ellipse cx={x} cy={y + 4} rx={w * 0.22} ry={8} fill="#4A1A16" stroke={c.lip} strokeWidth={1.8} />;
    case 'worried': return <g>{lipT}{line(`M ${L + 1},${y + 1} Q ${x},${y - 1.5} ${R - 1},${y + 1.5}`)}</g>;
    case 'frown': return <g>{line(`M ${L + 1},${y + 3} Q ${x},${y - 2.5} ${R - 1},${y + 3}`)}<path d={`M ${L + 4},${y + 3} Q ${x},${y + 6} ${R - 4},${y + 3}`} stroke={c.lipHi} strokeWidth={2.6} fill="none" opacity={0.6} /></g>;
    case 'cringe': return <g>
      <path d={`M ${L - 2},${y + 1} Q ${x},${y - 3} ${R + 2},${y + 2} L ${R},${y + 8} Q ${x},${y + 5} ${L},${y + 8} Z`} fill="#FBF6EE" stroke={c.lip} strokeWidth={1.8} />
      {[-0.25, 0, 0.25].map(k => <path key={k} d={`M ${x + k * w},${y - 1} L ${x + k * w},${y + 7}`} stroke="#B9A894" strokeWidth={1.2} />)}</g>;
    case 'side': return <g>{line(`M ${L + 3},${y + 1} Q ${x + 3},${y + 2} ${R + 1},${y - 3}`)}<path d={`M ${x - 2},${y + 3} Q ${x + 4},${y + 5} ${R - 3},${y + 1}`} stroke={c.lipHi} strokeWidth={2.4} fill="none" opacity={0.6} /></g>;
    case 'closed': case 'neutral': default: return <g>{lipT}{lipB}{line(`M ${L},${y} Q ${x},${y + 1.5} ${R},${y}`, 1.8)}</g>;
  }
};

/* ── hair & beard per view ── */
const plait = (x: number, y: number, n: number, c: Char, k = 1) => (
  <g>{Array.from({length: n}).map((_, i) => {
    const yy = y + i * 15 * k, xx = x + Math.sin(i * 0.6) * 2, w = (13 - i * 0.8) * k;
    return <g key={i}><ellipse cx={xx - w * 0.35} cy={yy} rx={w} ry={9 * k} fill={c.hair} transform={`rotate(-28,${xx - w * 0.35},${yy})`} />
      <ellipse cx={xx + w * 0.35} cy={yy + 7 * k} rx={w} ry={9 * k} fill={c.hair} transform={`rotate(28,${xx + w * 0.35},${yy + 7 * k})`} />
      <path d={`M ${xx - w * 0.9},${yy - 3} Q ${xx - w * 0.3},${yy + 2} ${xx + w * 0.1},${yy - 6}`} stroke={c.hairHi} strokeWidth={2.2} fill="none" opacity={0.8} /></g>;
  })}
    <rect x={x - 6 * k} y={y + n * 15 * k - 4} width={12 * k} height={6 * k} rx={2} fill={c.trim} />
    <path d={`M ${x - 7 * k},${y + n * 15 * k + 2} Q ${x},${y + n * 15 * k + 26 * k} ${x + 8 * k},${y + n * 15 * k + 2} Z`} fill={c.hair} /></g>
);

const HairBack: React.FC<{c: Char; v: View}> = ({c, v}) => {
  if (c.id === 'kabir') return null;
  if (v === 'front') return <path d="M -46,-14 C -50,-52 -22,-66 2,-64 C 28,-64 50,-50 47,-14 C 48,4 46,20 40,30 L -40,30 C -46,20 -48,4 -46,-14 Z" fill={c.hair} />;
  if (v === 'q') return <path d="M -48,-16 C -50,-54 -20,-66 4,-64 C 30,-62 48,-48 44,-14 C 44,6 40,22 32,34 L -44,34 C -50,18 -50,0 -48,-16 Z" fill={c.hair} />;
  if (v === 'side') return <g><path d="M -48,-22 C -52,-56 -20,-66 8,-62 C 30,-58 42,-44 38,-26 L -30,40 C -44,26 -50,4 -48,-22 Z" fill={c.hair} /></g>;
  return null;
};

const HairFront: React.FC<{c: Char; v: View}> = ({c, v}) => {
  const hl = (d: string, w = 2.4) => <path d={d} stroke={c.hairHi} strokeWidth={w} fill="none" strokeLinecap="round" opacity={0.85} />;
  if (c.id === 'asha') {
    if (v === 'front') return <g>
      <path d="M -45,-2 C -49,-44 -26,-63 0,-61 C 26,-63 49,-44 45,-2 C 41,-26 26,-42 3,-46 L -3,-46 C -26,-42 -41,-26 -45,-2 Z" fill={c.hair} />
      {hl('M -4,-58 C -18,-56 -32,-46 -38,-30')}{hl('M 4,-58 C 18,-56 32,-46 38,-30')}{hl('M -10,-50 C -24,-46 -34,-36 -40,-20', 1.6)}
      <path d="M 0,-61 L 0,-47" stroke={c.hairHi} strokeWidth={1.2} opacity={0.5} />
    </g>;
    if (v === 'q') return <g>
      <path d="M -44,-8 C -48,-48 -18,-64 10,-60 C 34,-56 46,-40 42,-12 C 36,-32 24,-42 10,-44 C 4,-38 -10,-32 -24,-26 C -32,-22 -38,-16 -44,-8 Z" fill={c.hair} />
      {hl('M -28,-44 C -10,-56 10,-56 24,-50')}{hl('M -38,-24 C -28,-36 -12,-42 4,-44', 1.8)}
    </g>;
    if (v === 'side') return <g>
      <path d="M 36,-28 C 38,-48 20,-62 -6,-62 C -34,-62 -52,-42 -50,-14 C -50,6 -44,22 -34,30 C -24,26 -16,14 -12,2 C -10,-10 -10,-20 -2,-30 C 10,-38 24,-36 36,-28 Z" fill={c.hair} />
      {hl('M -30,-50 C -10,-60 10,-58 26,-48')}{hl('M -42,-30 C -36,-44 -20,-50 -4,-48', 1.8)}{hl('M -44,-8 C -40,4 -34,12 -28,18', 1.8)}
    </g>;
    return <g><path d="M -46,-10 C -52,-54 -20,-68 4,-66 C 32,-66 52,-50 48,-10 C 48,10 40,26 30,36 L -34,36 C -44,24 -48,8 -46,-10 Z" fill={c.hair} />
      {hl('M -24,-50 C -24,-20 -18,10 -10,30')}{hl('M 10,-56 C 12,-24 10,8 6,30')}{hl('M 30,-46 C 34,-20 30,6 24,26', 2)}</g>;
  }
  // Kabir: short wavy hair with volume on top, tidy faded sides
  if (v === 'front') return <g>
    <path d="M -44,-8 C -50,-40 -36,-66 -6,-68 C 10,-72 30,-66 40,-54 C 50,-42 48,-20 44,-8 C 40,-24 34,-34 24,-38 C 14,-44 0,-40 -12,-42 C -24,-40 -36,-30 -40,-16 Z" fill={c.hair} />
    <path d="M -44,-8 L -43,6 M 44,-8 L 43,6" stroke={c.hair} strokeWidth={5} opacity={0.6} />
    {hl('M -24,-56 C -10,-64 8,-66 24,-58', 2.6)}{hl('M -10,-50 C 0,-56 12,-56 22,-50', 2)}{hl('M -34,-40 C -28,-50 -18,-54 -8,-56', 1.8)}
  </g>;
  if (v === 'q') return <g>
    <path d="M -42,-10 C -48,-44 -30,-68 0,-68 C 20,-70 40,-62 46,-46 C 50,-34 46,-20 42,-12 C 36,-28 26,-38 12,-40 C -4,-42 -18,-38 -28,-28 C -34,-22 -38,-16 -42,-10 Z" fill={c.hair} />
    <path d="M -38,-12 L -36,10" stroke={c.hair} strokeWidth={6} opacity={0.55} />
    {hl('M -18,-58 C 0,-66 20,-64 34,-54', 2.6)}{hl('M -6,-50 C 6,-56 20,-54 30,-46', 2)}
  </g>;
  if (v === 'side') return <g>
    <path d="M 40,-38 C 42,-58 22,-70 -4,-69 C -32,-68 -50,-48 -48,-18 C -47,0 -44,14 -40,22 C -30,16 -20,8 -14,2 C -14,-10 -12,-22 -2,-30 C 12,-36 28,-33 40,-38 Z" fill={c.hair} />
    <path d="M -10,-2 L -6,10" stroke={c.hair} strokeWidth={7} opacity={0.55} strokeLinecap="round" />
    {hl('M -24,-58 C -4,-68 18,-66 32,-56', 2.6)}{hl('M -34,-40 C -22,-52 0,-56 18,-50', 2)}
  </g>;
  return <g><path d="M -46,-8 C -52,-46 -30,-70 2,-70 C 32,-70 52,-48 46,-8 C 46,10 40,24 30,30 C 20,34 -20,34 -30,30 C -40,24 -46,10 -46,-8 Z" fill={c.hair} />
    {hl('M -22,-56 C -24,-30 -20,-10 -14,2', 2)}{hl('M 8,-62 C 10,-34 8,-12 6,4', 2)}</g>;
};

const Beard: React.FC<{c: Char; v: View}> = ({c, v}) => {
  if (c.id !== 'kabir') return null;
  const d = v === 'front'
    ? 'M -42,6 C -42,27 -30,44 -12,50 C -4,53 4,53 12,50 C 30,44 42,27 42,6 C 39,17 32,24 21,27 C 19,39 -19,39 -21,27 C -32,24 -39,17 -42,6 Z'
    : v === 'q'
      ? 'M -36,4 C -34,27 -20,44 2,50 C 12,52 22,48 30,40 C 38,30 41,18 41,8 C 38,17 33,24 27,27 C 25,39 2,39 0,27 C -14,24 -28,15 -36,4 Z'
      : 'M -4,10 C -4,28 4,42 16,47 C 26,51 36,50 40,46 C 41,42 40,39 39,37 C 34,36 31,34 30,31 C 22,32 8,26 -4,10 Z';
  const mo = v === 'front' ? 'M -14,21 C -8,17 -2,18 0,20 C 2,18 8,17 14,21 C 8,23 -8,23 -14,21 Z'
    : v === 'q' ? 'M -2,21 C 4,17 10,18 13,20 C 16,18 22,17 27,21 C 20,23 4,23 -2,21 Z' : 'M 30,21 C 34,19 38,19 42,21 C 38,23 34,23 30,21 Z';
  return <g opacity={0.95}><path d={d} fill={c.hair} /><path d={mo} fill={c.hair} />
    <path d={d} fill="none" stroke={c.hairHi} strokeWidth={1.6} strokeDasharray="2 4" opacity={0.7} /></g>;
};

export const ProHead: React.FC<{c: Char; v: View; e: Expr; blink?: number; mode: Mode; uid: string}> = ({c, v, e, blink = 0, mode, uid}) => {
  const vv = v === 'back' ? 'front' : v;
  const face = FACE[c.id][vv];
  const shade = mode === 'A' ? 'url(#shadeA)' : 'url(#shadeB)';
  const line = mode === 'B' ? {stroke: INK, strokeWidth: 3.2, strokeLinejoin: 'round' as const} : {stroke: c.skinSh, strokeWidth: 1.2};
  if (v === 'back') return (
    <g><g filter={shade}><path d={face} fill={c.skin} />
      {[-1, 1].map(s => <ellipse key={s} cx={s * 43} cy={4} rx={8} ry={12} fill={c.skin} />)}</g>
      <g filter={shade}><HairFront c={c} v="back" /></g>
      {c.id === 'asha' && <g transform="translate(-2,26)" filter={shade}>{plait(0, 0, 4, c, 1.05)}</g>}
      {mode === 'B' && <path d={face} fill="none" {...line} opacity={0.5} />}</g>
  );
  const ear = v === 'front' ? [[-41, 4], [41, 4]] : v === 'q' ? [[-36, 4]] : [[-6, 4]];
  const eyes: [number, number, number, number][] = v === 'front' ? [[-16, 0, 22, -1], [16, 0, 22, 1]] : v === 'q' ? [[-6, 0, 21, -1], [24, -1, 15, 1]] : [[29, -2, 10, 1]];
  const nose = v === 'front'
    ? <g><path d="M -5,15 C -2,18.5 2,18.5 5,15" stroke={c.skinSh} strokeWidth={2.2} fill="none" strokeLinecap="round" />
        <path d="M 3,-2 C 5,6 6,11 5,14" stroke={c.skinSh} strokeWidth={1.8} fill="none" opacity={0.7} />
        <ellipse cx={0} cy={13} rx={4} ry={2.4} fill={c.skinHi} opacity={0.6} /></g>
    : v === 'q'
      ? <g><path d="M 26,8 C 28,11 29,12 30,15 C 28,18 24,18 21,17" stroke={c.skinSh} strokeWidth={2.2} fill="none" strokeLinecap="round" strokeLinejoin="round" />
          <path d="M 16,16 Q 19,18.5 22,17" stroke={c.skinSh} strokeWidth={2} fill="none" /><ellipse cx={26} cy={12} rx={3} ry={2} fill={c.skinHi} opacity={0.6} /></g>
      : <path d="M 40,17 Q 38,19 36,18" stroke={c.skinSh} strokeWidth={2} fill="none" />;
  const mouth = v === 'front' ? <MouthArt c={c} x={0} y={29} w={c.id === 'asha' ? 21 : 23} m={e.mouth} />
    : v === 'q' ? <MouthArt c={c} x={14} y={29} w={c.id === 'asha' ? 19 : 21} m={e.mouth} far={0.75} />
      : <path d={e.mouth === 'laugh' || e.mouth.startsWith('talk') || e.mouth === 'o' ? 'M 41,28 Q 35,33 40,36' : e.mouth === 'smile' ? 'M 42,29 Q 37,31 34,27' : 'M 42,29 L 36,29'} stroke="#3A1712" strokeWidth={2.2} fill="none" strokeLinecap="round" />;
  const blushX = v === 'front' ? [-24, 24] : v === 'q' ? [-12, 30] : [16];
  return (
    <g>
      <HairBack c={c} v={v} />
      {ear.map(([x, y], i) => <g key={i} filter={shade}><ellipse cx={x} cy={y} rx={8} ry={12.5} fill={c.skin} {...(mode === 'B' ? line : {})} />
        <path d={`M ${x + (x < 0 ? 2 : -2)},${y - 6} q ${x < 0 ? 3 : -3},6 0,12`} stroke={c.skinSh} strokeWidth={2} fill="none" />
        {c.id === 'asha' && <g><circle cx={x} cy={y + 17} r={5.5} fill="none" stroke="#D9A43C" strokeWidth={2.4} /></g>}</g>)}
      <g filter={shade}><path d={face} fill={c.skin} /></g>
      {mode === 'B' && <path d={face} fill="none" {...line} />}
      {blushX.map((x, i) => <ellipse key={i} cx={x} cy={14} rx={9} ry={5} fill="#E0806A" opacity={0.18 + 0.35 * (e.blush ?? 0)} />)}
      <Beard c={c} v={v} />
      {eyes.map(([x, y, w, o], i) => <Eye key={i} c={c} x={x} y={y} w={w} h={c.id === 'asha' ? 8.6 : 7.8} outer={o} e={e} blink={blink} uid={`${uid}-e${i}`} mode={mode} />)}
      {eyes.map(([x, y, w, o], i) => <Brow key={`b${i}`} c={c} x={x} y={y - 15} w={w + 6} inner={-o} e={e} which={i === 0 ? -1 : 1} />)}
      {nose}
      {mouth}
      <g filter={shade}><HairFront c={c} v={v} /></g>
    </g>
  );
};

/* ═══════════════ BODY ═══════════════ */
type P = [number, number];
const rad = (d: number) => (d * Math.PI) / 180;
const step = (p: P, ang: number, len: number): P => [p[0] + Math.sin(rad(ang)) * len, p[1] + Math.cos(rad(ang)) * len];
/** a tapered limb segment with round joints (width wa at a, wb at b). All sub-shapes wind clockwise, so several
 *  limbs concatenated into one path union cleanly under the nonzero fill rule (no holes at the joints). */
const circ = (p: P, r: number) => `M ${p[0] - r},${p[1]} A ${r},${r} 0 1 1 ${p[0] + r},${p[1]} A ${r},${r} 0 1 1 ${p[0] - r},${p[1]} Z`;
const limb = (a: P, b: P, wa: number, wb: number) => {
  const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
  let q: P[] = [[a[0] + nx * wa / 2, a[1] + ny * wa / 2], [b[0] + nx * wb / 2, b[1] + ny * wb / 2], [b[0] - nx * wb / 2, b[1] - ny * wb / 2], [a[0] - nx * wa / 2, a[1] - ny * wa / 2]];
  let area = 0; for (let i = 0; i < 4; i++) {const p1 = q[i], p2 = q[(i + 1) % 4]; area += p1[0] * p2[1] - p2[0] * p1[1];}
  if (area < 0) q = q.reverse();
  return `M ${q.map(p => `${p[0]},${p[1]}`).join(' L ')} Z ${circ(a, wa / 2)} ${circ(b, wb / 2)}`;
};

export type HandK = 'relaxed' | 'open' | 'point' | 'fist' | 'hold' | 'phone' | 'wave' | 'chin';
const HAND: Record<HandK, {palm: string; fingers: [number, number, number, number, number][]; extra?: string}> = {
  relaxed: {palm: 'M -10,0 C -13,9 -13,21 -10,29 C -7,37 -2,42 3,42 C 8,41 10,36 11,30 C 12,21 12,10 9,0 Z', fingers: [[-10, 8, -18, 24, 7.6]]},
  open: {palm: 'M -12,0 C -14,8 -14,18 -11,26 L 12,26 C 14,18 14,8 12,0 Z', fingers: [[-8, 24, -11, 46, 6.6], [-2, 25, -2, 51, 6.8], [4, 25, 6, 48, 6.6], [10, 23, 14, 41, 6], [-11, 9, -23, 24, 7.6]]},
  wave: {palm: 'M -12,0 C -14,8 -14,18 -11,26 L 12,26 C 14,18 14,8 12,0 Z', fingers: [[-8, 24, -15, 45, 6.6], [-2, 25, -4, 51, 6.8], [4, 25, 8, 48, 6.6], [10, 23, 17, 40, 6], [-11, 9, -25, 19, 7.6]]},
  point: {palm: 'M -12,0 C -15,9 -15,22 -9,29 C -4,34 7,34 11,27 C 13,20 13,8 10,0 Z', fingers: [[4, 26, 6, 54, 6.6], [-11, 9, -18, 22, 7.4]]},
  fist: {palm: 'M -12,0 C -16,9 -16,22 -10,30 C -4,35 7,34 11,28 C 14,20 13,8 10,0 Z', fingers: [[-11, 11, -5, 24, 7.6]]},
  hold: {palm: 'M -12,0 C -16,9 -16,22 -10,30 C -4,35 7,34 11,28 C 14,20 13,8 10,0 Z', fingers: [[-12, 11, -15, 24, 7.6]]},
  chin: {palm: 'M -12,0 C -16,9 -16,22 -10,30 C -4,35 7,34 11,28 C 14,20 13,8 10,0 Z', fingers: [[-11, 13, -7, 26, 7.4]]},
  phone: {palm: 'M -11,0 C -13,8 -13,17 -10,24 L 11,24 C 13,17 13,8 11,0 Z', fingers: [[-11, 11, -9, 32, 7.4], [9, 18, 13, 36, 6.2]],
    extra: 'phone'},
};
const Hand: React.FC<{c: Char; k: HandK; mode: Mode; flip?: boolean}> = ({c, k, mode, flip}) => {
  const h = HAND[k];
  const shade = mode === 'A' ? 'url(#shadeA)' : 'url(#shadeB)';
  const ol = mode === 'B' ? 5.8 : 2.4, olc = mode === 'B' ? INK : c.skinSh;
  return (
    <g transform={flip ? 'scale(-1,1)' : undefined}>
      {h.extra === 'phone' && <g><rect x={-15} y={16} width={30} height={54} rx={6} fill="#22252E" stroke={INK} strokeWidth={mode === 'B' ? 3 : 1.5} />
        <rect x={-11} y={21} width={22} height={42} rx={3} fill="#A9CDEE" /></g>}
      {h.fingers.map(([x1, y1, x2, y2, w], i) => <path key={i} d={`M ${x1},${y1} L ${x2},${y2}`} stroke={olc} strokeWidth={w + ol} strokeLinecap="round" />)}
      <path d={h.palm} fill={c.skin} stroke={olc} strokeWidth={mode === 'B' ? 2.9 : 1.2} strokeLinejoin="round" />
      <g filter={shade}><path d={h.palm} fill={c.skin} />
        {h.fingers.map(([x1, y1, x2, y2, w], i) => <path key={i} d={`M ${x1},${y1} L ${x2},${y2}`} stroke={c.skin} strokeWidth={w} strokeLinecap="round" />)}</g>
      {(k === 'fist' || k === 'hold' || k === 'chin' || k === 'point') && <path d="M -8,22 C -3,26 4,26 9,22 M -6,28 C -2,30 3,30 7,28" stroke={c.skinSh} strokeWidth={1.8} fill="none" />}
      {k === 'relaxed' && <path d="M -3,30 C -2,36 -1,39 0,41 M 4,29 C 5,34 6,37 6,39" stroke={c.skinSh} strokeWidth={1.6} fill="none" />}
    </g>
  );
};

export type ProPose = {
  view: View; lean?: number; tilt?: number; headView?: View;
  armL: [number, number]; armR: [number, number];  // absolute screen angles of upper arm and forearm (0 = down, + = toward screen-right)
  legL: [number, number]; legR: [number, number];  // absolute thigh and shin angles
  handL?: HandK; handR?: HandK; handLrot?: number; handRrot?: number; y?: number;
};

export const Pro: React.FC<{c: Char; pose: ProPose; e: Expr; mode: Mode; uid: string; blink?: number; breathe?: number; handOnly?: HandK; explode?: boolean}> =
  ({c, pose, e, mode, uid, blink = 0, breathe = 0, handOnly, explode}) => {
  if (handOnly) return <Hand c={c} k={handOnly} mode={mode} />;
  const X = (dx: number, dy: number, el: React.ReactNode) => explode ? <g transform={`translate(${dx},${dy})`}>{el}</g> : el;
  const v = pose.view, lean = pose.lean ?? 0;
  const shade = mode === 'A' ? 'url(#shadeA)' : 'url(#shadeB)';
  const OL = mode === 'B' ? 3.4 : 0;            // outline pass width (each side)
  const olc = mode === 'B' ? INK : 'none';
  const T = c.torso, hs = c.headScale;
  const R = (p: P): P => {const a = rad(lean), cs = Math.cos(a), sn = Math.sin(a); return [p[0] * cs - p[1] * sn, p[0] * sn + p[1] * cs];};
  // shoulder / hip anchor points per view
  const sx = v === 'front' || v === 'back' ? [-c.sw / 2, c.sw / 2] : v === 'q' ? [-c.sw * 0.4 + 4, c.sw * 0.32 + 4] : [2, 6];
  const hx = v === 'front' || v === 'back' ? [-c.hw / 2 + c.wThigh / 2, c.hw / 2 - c.wThigh / 2] : v === 'q' ? [-c.hw * 0.34 + 6, c.hw * 0.26 + 6] : [-2, 4];
  const sIn = v === 'front' || v === 'back' ? 7 : 0;
  const shL = R([sx[0] + sIn, -T + 24 + breathe]), shR = R([sx[1] - sIn, -T + 24 + breathe]);
  const hipL: P = [hx[0], -4], hipR: P = [hx[1], -4];
  const arm = (s: P, a: [number, number]): P[] => {const e1 = step(s, a[0] + lean, c.upper), w = step(e1, a[1] + lean, c.fore); return [s, e1, w];};
  const leg = (h: P, a: [number, number]): P[] => {const k = step(h, a[0], c.thigh), an = step(k, a[1], c.shin); return [h, k, an];};
  const aL = arm(shL, pose.armL), aR = arm(shR, pose.armR), lL = leg(hipL, pose.legL), lR = leg(hipR, pose.legR);
  const neck = R([v === 'side' ? 8 : v === 'q' ? 8 : 0, -T]);
  const headC = R([v === 'side' ? 12 : v === 'q' ? 10 : 0, -T - 4 - 50 * hs]);

  const legShape = (pts: P[], far: boolean, key: string) => {
    const [h, k, a] = pts;
    const d = limb(h, k, c.wThigh, c.wKnee) + ' ' + limb(k, a, c.wKnee, c.wAnkle);
    const dir = Math.sign((v === 'side' || v === 'q') ? 1 : (h[0] < 0 ? -1 : 1));
    const toe: P = v === 'front' || v === 'back' ? [a[0], a[1] + 10] : [a[0] + 22 * dir, a[1] + 8];
    const shoe = v === 'front' || v === 'back'
      ? `M ${a[0] - 17},${a[1] - 4} C ${a[0] - 22},${a[1] + 18} ${a[0] + 22},${a[1] + 18} ${a[0] + 17},${a[1] - 4} C ${a[0] + 10},${a[1] - 11} ${a[0] - 10},${a[1] - 11} ${a[0] - 17},${a[1] - 4} Z`
      : `M ${a[0] - 14},${a[1] - 8} C ${a[0] - 16},${a[1] + 8} ${a[0] - 10},${a[1] + 13} ${a[0]},${a[1] + 13} L ${toe[0] + 6},${toe[1] + 5} C ${toe[0] + 14},${toe[1] + 4} ${toe[0] + 14},${toe[1] - 8} ${toe[0]},${toe[1] - 10} C ${a[0] + 4},${a[1] - 12} ${a[0] - 8},${a[1] - 12} ${a[0] - 14},${a[1] - 8} Z`;
    return (
      <g key={key} opacity={far ? 1 : 1}>
        {mode === 'B' && <path d={d} fill={olc} stroke={olc} strokeWidth={OL * 2} strokeLinejoin="round" />}
        <g filter={shade}><path d={d} fill={far ? c.pantsSh : c.pants} /></g>
                <path d={`M ${k[0] - c.wKnee * 0.3},${k[1] - 6} q ${c.wKnee * 0.3},6 ${c.wKnee * 0.6},0`} stroke={c.pantsSh} strokeWidth={2} fill="none" />
        <g filter={shade}><path d={shoe} fill={c.shoe} /></g>
        <path d={shoe} fill="none" stroke={mode === 'B' ? INK : c.shoeSole} strokeWidth={mode === 'B' ? 3 : 1.4} strokeLinejoin="round" />
        <path d={v === 'front' || v === 'back' ? `M ${a[0] - 16},${a[1] + 7} Q ${a[0]},${a[1] + 13} ${a[0] + 16},${a[1] + 7}` : `M ${a[0] - 13},${a[1] + 9} L ${toe[0] + 10},${toe[1] + 3}`}
              stroke={c.shoeSole} strokeWidth={4} strokeLinecap="round" />
      </g>
    );
  };
  const armShape = (pts: P[], hand: HandK, rot: number, flip: boolean, far: boolean, key: string) => {
    const [s, el, w] = pts;
    const sleeveEnd = c.id === 'asha' ? 0.55 : 0.18;      // Asha: ¾ sleeve; Kabir: sleeve rolled just below the elbow
    const se: P = [el[0] + (w[0] - el[0]) * sleeveEnd, el[1] + (w[1] - el[1]) * sleeveEnd];
    const sleeve = limb(s, el, c.wArm + 6, c.wElbow + 6) + ' ' + limb(el, se, c.wElbow + 6, c.wElbow + 4);
    const skin = limb(el, w, c.wElbow, c.wWrist);
    const ang = (Math.atan2(w[0] - el[0], w[1] - el[1]) * 180) / Math.PI;
    return (
      <g key={key}>
        {mode === 'B' && <path d={skin + ' ' + sleeve} fill={olc} stroke={olc} strokeWidth={OL * 2} strokeLinejoin="round" />}
        <g filter={shade}><path d={skin} fill={far ? c.skinSh : c.skin} /></g>
        <g filter={shade}><path d={sleeve} fill={far ? c.topSh : c.top} /></g>
        {(() => {const dx = w[0] - el[0], dy = w[1] - el[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L * (c.wElbow / 2 + 4), ny = dx / L * (c.wElbow / 2 + 4);
          return <path d={`M ${se[0] + nx},${se[1] + ny} L ${se[0] - nx},${se[1] - ny}`} stroke={c.id === 'asha' ? c.trim : c.topSh} strokeWidth={7} strokeLinecap="round" />;})()}
        {c.id === 'asha' && <path d={`M ${w[0] - 7},${w[1] - 2} q 7,4 14,0`} stroke="#D9A43C" strokeWidth={3.2} fill="none" />}
        {c.id === 'kabir' && flip && <rect x={w[0] - 8} y={w[1] - 8} width={16} height={9} rx={2} fill="#3A3330" />}
        <g transform={`translate(${w[0]},${w[1]}) rotate(${-ang + rot})`}><Hand c={c} k={hand} mode={mode} flip={flip} /></g>
      </g>
    );
  };

  // torso per view
  const N = neck;
  const torsoFront = (w: number) => {
    const s = c.sw / 2 * w, wa = c.waist / 2 * w, hp = c.hw / 2 * w + 4, hem = c.id === 'asha' ? 46 : 20;
    return `M ${N[0] - 14},${N[1] + 2} C ${N[0] - s * 0.6},${N[1] + 2} ${-s - 4},${-T + 10} ${-s - 2},${-T + 30}
      C ${-s},${-T + 70} ${-wa - 2},${-T + 110} ${-wa},${-T + 130} C ${-wa - 4},${-40} ${-hp},${-20} ${-hp - 6},${hem}
      L ${hp + 6},${hem} C ${hp},${-20} ${wa + 4},${-40} ${wa},${-T + 130} C ${wa + 2},${-T + 110} ${s},${-T + 70} ${s + 2},${-T + 30}
      C ${s + 4},${-T + 10} ${N[0] + s * 0.6},${N[1] + 2} ${N[0] + 14},${N[1] + 2} Z`;
  };
  const torsoSide = () => {
    const hem = c.id === 'asha' ? 46 : 20;
    return `M ${N[0] - 10},${N[1] + 2} C ${-26},${-T + 6} ${-32},${-T + 50} ${-30},${-T + 90} C ${-28},${-60} ${-34},${-20} ${-34},${hem}
      L ${38},${hem} C ${36},${-20} ${30},${-60} ${28},${-T + 120} C ${40},${-T + 90} ${42},${-T + 50} ${30},${-T + 20} C ${24},${-T + 6} ${N[0] + 10},${N[1]} ${N[0] + 10},${N[1] + 2} Z`;
  };
  const torso = v === 'side' ? torsoSide() : torsoFront(v === 'q' ? 0.82 : 1);
  const torsoShift = v === 'q' ? 6 : 0;
  const details = () => {
    if (v === 'back') return <path d={`M 0,${-T + 10} L 0,${20}`} stroke={c.topSh} strokeWidth={2} />;
    if (c.id === 'asha') {     // kurti: round neckline with embroidered border, side slits, hem border
      const cx = v === 'q' ? 10 : v === 'side' ? 14 : 0;
      return <g>
        <path d={`M ${cx - 16},${-T + 2} Q ${cx},${-T + 24} ${cx + 16},${-T + 2}`} fill={c.skin} stroke={c.trim} strokeWidth={4} />
        {v !== 'side' && <path d={`M ${cx},${-T + 22} L ${cx},${-T + 60}`} stroke={c.trim} strokeWidth={3} />}
        {Array.from({length: 7}).map((_, i) => <circle key={i} cx={cx - 13 + i * 4.4} cy={-T + 6 + Math.sin((i / 6) * Math.PI) * 13} r={1.5} fill="#F3D27A" />)}
        <path d={`M ${-c.hw / 2 - 8},${38} L ${c.hw / 2 + 8},${38}`} stroke={c.trim} strokeWidth={6} transform={v === 'q' ? 'scale(0.82,1) translate(8,0)' : undefined} />
        <path d={`M ${-c.hw / 2},${10} L ${-c.hw / 2 - 4},${44}`} stroke={c.topSh} strokeWidth={2} />
      </g>;
    }
    const cx = v === 'q' ? 12 : v === 'side' ? 18 : 0;    // Kabir: open collar over a white tee, buttons, chest pocket
    return <g>
      <path d={`M ${cx - 14},${-T + 2} L ${cx},${-T + 30} L ${cx + 14},${-T + 2} Z`} fill={c.trim} />
      {v !== 'side' && <g><path d={`M ${cx - 16},${-T} L ${cx - 30},${-T + 26} L ${cx - 4},${-T + 34} Z M ${cx + 16},${-T} L ${cx + 30},${-T + 26} L ${cx + 4},${-T + 34} Z`} fill={c.top} stroke={mode === 'B' ? INK : c.topSh} strokeWidth={mode === 'B' ? 2.4 : 1.4} strokeLinejoin="round" />
        <path d={`M ${cx},${-T + 34} L ${cx},${16}`} stroke={c.topSh} strokeWidth={2.6} />
        {[-T + 70, -T + 110, -T + 150].map(y => <circle key={y} cx={cx + 4} cy={y} r={2.6} fill={c.trim} />)}
        <rect x={cx + 14} y={-T + 50} width={26} height={24} rx={3} fill="none" stroke={c.topSh} strokeWidth={2.2} /></g>}
    </g>;
  };

  const farArmFirst = v === 'q' || v === 'side';
  const L = <>{legShape(lL, v === 'side', 'lL')}</>;
  const Rr = <>{legShape(lR, false, 'lR')}</>;
  return (
    <g transform={`translate(0,${pose.y ?? 0})`}>
      {farArmFirst && armShape(aR, pose.handR ?? 'relaxed', pose.handRrot ?? 0, false, true, 'aR')}
      {X(-26, 60, L)}{X(26, 60, Rr)}
      {/* neck */}
      {X(0, -30, <g filter={shade}><path d={limb([N[0], N[1] + 10], [headC[0] - (v === 'side' ? 6 : 0), headC[1] + 30 * hs], (c.id === 'kabir' ? 40 : 30) * hs + 4, (c.id === 'kabir' ? 38 : 28) * hs)} fill={c.skin} /></g>)}
      {mode === 'B' && <path d={torso} fill="none" stroke={INK} strokeWidth={OL * 2} strokeLinejoin="round" transform={`translate(${torsoShift},0)`} />}
      <g transform={`translate(${torsoShift},0)`}>
        <g filter={shade}><path d={torso} fill={c.top} /></g>
        {mode === 'A' && <path d={torso} fill="none" stroke={c.topSh} strokeWidth={1.4} />}
        {details()}
        <path d={`M ${-c.waist / 2 + 8},${-T + 120} q 6,14 0,30 M ${c.waist / 2 - 8},${-T + 124} q -6,14 0,30`} stroke={c.topSh} strokeWidth={2} fill="none" opacity={0.8} />
      </g>
      {X(0, -70, <g transform={`translate(${headC[0]},${headC[1]}) rotate(${(pose.tilt ?? 0) + lean}) scale(${hs})`}>
        <ProHead c={c} v={pose.headView ?? v} e={e} blink={blink} mode={mode} uid={uid} />
      </g>)}
      {/* Asha's braid falls forward over her right shoulder */}
      {c.id === 'asha' && v !== 'back' && (pose.headView ?? v) !== 'back' && X(0, -70,
        <g filter={shade} transform={`translate(${headC[0] + (v === 'side' ? -26 : v === 'q' ? -30 : -36) * hs},${headC[1] + 22 * hs})`}>{plait(0, 0, 8, c, hs * 1.05)}</g>)}
      {!farArmFirst && X(60, 0, armShape(aR, pose.handR ?? 'relaxed', pose.handRrot ?? 0, false, false, 'aR'))}
      {X(-60, 0, armShape(aL, pose.handL ?? 'relaxed', pose.handLrot ?? 0, true, false, 'aL'))}
      {explode && [[...aL], [...aR], [...lL], [...lR]].map((pts, j) => pts.map((p, i) => <circle key={`${j}-${i}`} cx={p[0] + [-60, 60, -26, 26][j]} cy={p[1] + (j > 1 ? 60 : 0)} r={6} fill="#E2574C" stroke="#FFF" strokeWidth={2} />))}
    </g>
  );
};

/* ── reusable poses (angles in degrees, absolute) ── */
export const PP: Record<string, ProPose> = {
  front: {view: 'front', armL: [-7, -2], armR: [7, 2], legL: [3, 1], legR: [-3, -1], handL: 'relaxed', handR: 'relaxed'},
  q: {view: 'q', armL: [-4, 4], armR: [5, 8], legL: [4, 2], legR: [-6, -2], handL: 'relaxed', handR: 'relaxed'},
  side: {view: 'side', armL: [-4, 8], armR: [6, 14], legL: [2, 0], legR: [-4, -2], handL: 'relaxed', handR: 'relaxed'},
  back: {view: 'back', armL: [-7, -2], armR: [7, 2], legL: [3, 1], legR: [-3, -1], handL: 'relaxed', handR: 'relaxed'},
  walkContact: {view: 'side', lean: 3, armL: [-26, -18], armR: [26, 44], legL: [-24, -14], legR: [26, 2], handL: 'fist', handR: 'fist'},
  walkPass: {view: 'side', lean: 2, y: -6, armL: [-6, 4], armR: [6, 18], legL: [-4, -2], legR: [18, -36], handL: 'fist', handR: 'fist'},
  sit: {view: 'side', lean: -4, armL: [8, 70], armR: [12, 80], legL: [88, 0], legR: [84, -4], handL: 'relaxed', handR: 'relaxed', y: 0},
  talk: {view: 'q', tilt: -4, armL: [30, 110], armR: [-10, -40], legL: [4, 2], legR: [-6, -2], handL: 'open', handR: 'relaxed', handLrot: -30},
  explain: {view: 'q', tilt: 3, armL: [14, 105], armR: [28, 140], legL: [4, 2], legR: [-6, -2], handL: 'open', handR: 'point', handLrot: 10, handRrot: 0},
  think: {view: 'q', tilt: -6, armL: [12, 166], armR: [4, 8], legL: [4, 2], legR: [-6, -2], handL: 'chin', handR: 'fist'},
};
