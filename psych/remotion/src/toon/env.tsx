/**
 * Reusable outlined environments (1920×1080, one-point perspective, vanishing point at VP).
 * Every room is built from the same helpers, so new rooms are mostly re-arrangements and re-colours.
 */
import React from 'react';
import {INK} from './rig';

export const VP: [number, number] = [960, 430];
const L = 3.4, Li = 2.2;
const st = (fill: string, w = L) => ({fill, stroke: INK, strokeWidth: w, strokeLinejoin: 'round' as const});
/** project a back-wall-plane x at depth y (floor) toward the viewer */
const px = (x: number, yBack: number, y: number) => VP[0] + (x - VP[0]) * ((y - VP[1]) / (yBack - VP[1]));

export const Room: React.FC<{wall: string; side: string; ceil: string; floor: string; back: [number, number, number, number];
  planks?: string; tiles?: [string, string]; children?: React.ReactNode}> = ({wall, side, ceil, floor, back, planks, tiles, children}) => {
  const [x1, y1, x2, y2] = back;
  return (
    <g>
      <path d={`M 0,0 L 1920,0 L ${x2},${y1} L ${x1},${y1} Z`} {...st(ceil)} />
      <path d={`M 0,0 L ${x1},${y1} L ${x1},${y2} L 0,1080 Z`} {...st(side)} />
      <path d={`M 1920,0 L ${x2},${y1} L ${x2},${y2} L 1920,1080 Z`} {...st(side)} />
      <rect x={x1} y={y1} width={x2 - x1} height={y2 - y1} {...st(wall)} />
      <path d={`M 0,1080 L ${x1},${y2} L ${x2},${y2} L 1920,1080 Z`} {...st(floor)} />
      {planks && Array.from({length: 15}).map((_, i) => {
        const x = x1 + ((x2 - x1) / 14) * i;
        return <path key={i} d={`M ${x},${y2} L ${px(x, y2, 1080)},1080`} stroke={planks} strokeWidth={2} />;
      })}
      {planks && [0.25, 0.55].map((k, i) => <path key={`h${i}`} d={`M 0,${y2 + (1080 - y2) * k * 1.1} L 1920,${y2 + (1080 - y2) * k * 1.1}`} stroke={planks} strokeWidth={1.5} opacity={0.5} />)}
      {tiles && (() => {
        const rows: React.ReactNode[] = [];
        const ys = [0, 0.08, 0.18, 0.31, 0.47, 0.67, 0.92, 1.25].map(k => y2 + (1080 - y2) * k);
        for (let r = 0; r < ys.length - 1; r++)
          for (let c = -8; c < 22; c++) {
            const xa = x1 + c * 95, xb = xa + 95;
            const p = [[px(xa, y2, ys[r]), ys[r]], [px(xb, y2, ys[r]), ys[r]], [px(xb, y2, ys[r + 1]), ys[r + 1]], [px(xa, y2, ys[r + 1]), ys[r + 1]]];
            if ((r + c) % 2) rows.push(<path key={`${r}-${c}`} d={`M ${p.map(q => q.join(',')).join(' L ')} Z`} fill={tiles[1]} />);
          }
        return <g>{rows}</g>;
      })()}
      <path d={`M 0,1080 L ${x1},${y2} L ${x2},${y2} L 1920,1080`} fill="none" stroke={INK} strokeWidth={L} />
      {children}
    </g>
  );
};

export const Plant: React.FC<{x: number; y: number; s?: number; pot?: string; leaf?: string}> = ({x, y, s = 1, pot = '#C46A4C', leaf = '#5E8A5A'}) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    {[[-40, -150, -70], [0, -175, -5], [38, -145, 60], [-20, -110, -40], [24, -105, 35]].map(([lx, ly, r], i) => (
      <g key={i}><path d={`M 0,-40 Q ${lx * 0.4},${ly * 0.5} ${lx},${ly}`} stroke="#4A6B46" strokeWidth={4} fill="none" />
        <ellipse cx={lx} cy={ly} rx={22} ry={38} transform={`rotate(${r},${lx},${ly})`} {...st(leaf, Li + 0.6)} />
        <path d={`M ${lx},${ly - 30} L ${lx},${ly + 30}`} stroke="#3E5E3A" strokeWidth={1.8} transform={`rotate(${r},${lx},${ly})`} /></g>))}
    <path d="M -38,-46 L 38,-46 L 30,10 L -30,10 Z" {...st(pot)} />
    <path d="M -42,-52 L 42,-52 L 42,-40 L -42,-40 Z" {...st(pot)} />
  </g>
);

export const Frame: React.FC<{x: number; y: number; w: number; h: number; art: React.ReactNode; color?: string}> = ({x, y, w, h, art, color = '#6B4A35'}) => (
  <g><rect x={x} y={y} width={w} height={h} {...st(color)} /><rect x={x + 8} y={y + 8} width={w - 16} height={h - 16} {...st('#F3E9D7', Li)} />
    <g transform={`translate(${x + 8},${y + 8})`}>{art}</g></g>
);

/* ═══════════════ BEDROOM (evening, lamp on) ═══════════════ */
export const Bedroom: React.FC<{night?: number}> = ({night = 0.35}) => (
  <g>
    <defs>
      <radialGradient id="lampglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#FFD48A" stopOpacity={0.55} /><stop offset="1" stopColor="#FFD48A" stopOpacity={0} /></radialGradient>
      <linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#24344F" /><stop offset="1" stopColor="#3E5272" /></linearGradient>
      <pattern id="wallp" width={36} height={36} patternUnits="userSpaceOnUse"><path d="M 18,6 l 4,6 -4,6 -4,-6 Z" fill="#D2BD98" opacity={0.6} /></pattern>
    </defs>
    <Room wall="#E2CFAD" side="#D4BE99" ceil="#EADCC3" floor="#B08660" back={[330, 120, 1590, 700]} planks="#96704E">
      <rect x={330} y={120} width={1260} height={580} fill="url(#wallp)" />
      {/* window, curtains, night city */}
      <rect x={430} y={210} width={330} height={300} {...st('#F1E9DA')} />
      <rect x={446} y={226} width={298} height={268} fill="url(#nsky)" stroke={INK} strokeWidth={Li} />
      {[[460, 400, 60, 94], [524, 360, 50, 134], [580, 420, 70, 74], [656, 380, 74, 114]].map(([x, y, w, h], i) => (
        <g key={i}><rect x={x} y={y} width={w} height={h} fill="#1B2840" />
          {[0, 1, 2, 3].map(j => ((i + j) % 3) ? <rect key={j} x={x + 8 + (j % 2) * 22} y={y + 12 + Math.floor(j / 2) * 26} width={10} height={12} fill="#F2C46A" /> : null)}</g>))}
      {[[520, 260], [610, 250], [700, 280], [480, 300]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={2.4} fill="#F3E9D7" />)}
      <path d="M 595,226 L 595,494 M 446,360 L 744,360" stroke="#F1E9DA" strokeWidth={10} /><path d="M 595,226 L 595,494 M 446,360 L 744,360" stroke={INK} strokeWidth={1.4} fill="none" opacity={0.5} />
      <path d="M 410,196 L 780,196" stroke="#6B4A35" strokeWidth={8} strokeLinecap="round" />
      <path d="M 400,200 C 420,300 400,420 418,560 L 470,560 C 462,420 480,300 470,200 Z" {...st('#C46A4C')} />
      <path d="M 790,200 C 770,300 790,420 772,560 L 720,560 C 728,420 710,300 720,200 Z" {...st('#C46A4C')} />
      <path d="M 432,230 C 440,330 428,440 440,550 M 758,230 C 750,330 762,440 750,550" stroke="#A8543B" strokeWidth={3} fill="none" />
      {/* string lights */}
      <path d="M 880,250 Q 1180,350 1480,250" stroke="#5A4636" strokeWidth={2} fill="none" />
      {[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95].map((k, i) => {
        const x = (1 - k) ** 2 * 880 + 2 * k * (1 - k) * 1180 + k * k * 1480, y = (1 - k) ** 2 * 250 + 2 * k * (1 - k) * 350 + k * k * 250;
        return <g key={i}><circle cx={x} cy={y + 8} r={14} fill="#FFD48A" opacity={0.25} /><circle cx={x} cy={y + 8} r={5} fill="#FFE2A6" stroke={INK} strokeWidth={1.4} /></g>;
      })}
      <Frame x={980} y={300} w={130} h={100} art={<g><rect width={114} height={84} fill="#9CB7C9" /><path d="M 0,60 Q 30,40 60,56 T 114,50 L 114,84 L 0,84 Z" fill="#6E8F6A" /><circle cx={84} cy={26} r={10} fill="#F2C46A" /></g>} />
      <Frame x={1140} y={290} w={100} h={130} color="#3E3A36" art={<g><rect width={84} height={114} fill="#E8C9A8" /><circle cx={42} cy={50} r={22} fill="#C46A4C" /><rect x={20} y={80} width={44} height={8} fill="#3E6F74" /></g>} />
      {/* wardrobe on the left wall */}
      <path d="M 60,170 L 290,245 L 290,770 L 60,905 Z" {...st('#946A48')} />
      <path d="M 175,208 L 175,838" stroke={INK} strokeWidth={Li} /><path d="M 160,500 l 0,40 M 190,505 l 0,40" stroke={INK} strokeWidth={5} strokeLinecap="round" />
      <path d="M 60,170 L 290,245" stroke="#B08660" strokeWidth={10} />
      {/* bed */}
      <path d="M 900,640 L 900,470 C 900,430 930,420 960,420 L 1360,420 C 1390,420 1420,430 1420,470 L 1420,640 Z" {...st('#3E6F74')} />
      <path d="M 930,470 L 1390,470" stroke="#335D61" strokeWidth={6} />
      <path d="M 880,620 L 1440,620 L 1540,900 L 790,900 Z" {...st('#EFE2C9')} />
      {[0, 1, 2, 3, 4].map(i => <path key={i} d={`M ${900 + i * 120},640 L ${830 + i * 165},890`} stroke="#E0C99F" strokeWidth={10} opacity={0.7} />)}
      <path d="M 790,900 L 1540,900 L 1540,960 L 790,960 Z" {...st('#E2D2B2')} />
      <path d="M 950,560 C 940,520 990,510 1060,512 C 1120,514 1140,540 1130,580 C 1120,610 960,610 950,560 Z" {...st('#F7F0E2')} />
      <path d="M 1170,560 C 1160,520 1210,510 1280,512 C 1340,514 1360,540 1350,580 C 1340,610 1180,610 1170,560 Z" {...st('#F7F0E2')} />
      <path d="M 820,830 L 1510,830 L 1530,900 L 800,900 Z" {...st('#C46A4C', Li)} />
      <path d="M 860,830 L 850,900 M 940,830 L 935,900 M 1020,830 L 1020,900 M 1100,830 L 1104,900 M 1180,830 L 1188,900 M 1260,830 L 1272,900 M 1340,830 L 1356,900 M 1420,830 L 1440,900" stroke="#A8543B" strokeWidth={2} />
      {/* nightstand, lamp, books, clock */}
      <path d="M 1450,560 L 1580,560 L 1580,740 L 1450,740 Z" {...st('#946A48')} />
      <path d="M 1440,548 L 1590,548 L 1590,564 L 1440,564 Z" {...st('#7A563A')} />
      <path d="M 1460,640 L 1570,640" stroke={INK} strokeWidth={Li} /><circle cx={1515} cy={605} r={5} fill={INK} /><circle cx={1515} cy={690} r={5} fill={INK} />
      <ellipse cx={1520} cy={430} rx={150} ry={130} fill="url(#lampglow)" />
      <path d="M 1505,548 L 1535,548 L 1530,500 L 1510,500 Z" {...st('#C9A15A')} />
      <path d="M 1470,500 L 1570,500 L 1550,430 L 1490,430 Z" {...st('#E7B65C')} />
      <rect x={1456} y={528} width={50} height={10} {...st('#3E6F74', Li)} /><rect x={1460} y={518} width={44} height={10} {...st('#C46A4C', Li)} />
      <rect x={1548} y={520} width={30} height={28} rx={6} {...st('#F3E9D7', Li)} /><path d="M 1563,527 l 0,8 l 6,4" stroke={INK} strokeWidth={1.8} fill="none" />
      {/* rug, slippers, plant, laundry basket */}
      <path d="M 620,950 L 1660,950 L 1760,1080 L 520,1080 Z" {...st('#3E6F74')} />
      <path d="M 660,975 L 1640,975 L 1730,1080 M 600,1050 L 1720,1050" stroke="#E7B65C" strokeWidth={5} fill="none" />
      <ellipse cx={760} cy={990} rx={40} ry={14} {...st('#C46A4C', Li)} /><ellipse cx={830} cy={1000} rx={40} ry={14} {...st('#C46A4C', Li)} />
      <Plant x={820} y={690} s={1.05} />
      <path d="M 350,830 L 480,830 L 466,960 L 364,960 Z" {...st('#D9B98A')} />
      <path d="M 356,860 L 474,860 M 360,900 L 470,900" stroke="#B8955E" strokeWidth={4} />
      <path d="M 360,830 C 380,800 420,812 450,800 C 470,796 476,812 474,830" {...st('#9CB7C9', Li)} />
    </Room>
    {night > 0 && <rect width={1920} height={1080} fill="#1A2540" opacity={night} style={{mixBlendMode: 'multiply'}} />}
    <ellipse cx={1520} cy={470} rx={420} ry={330} fill="url(#lampglow)" opacity={0.6} />
  </g>
);

/* ═══════════════ CAFÉ (late afternoon) ═══════════════ */
export const Cafe: React.FC = () => (
  <g>
    <defs>
      <pattern id="brick" width={64} height={32} patternUnits="userSpaceOnUse">
        <rect width={64} height={32} fill="#C97B5A" />
        <path d="M 0,0 L 64,0 M 0,16 L 64,16 M 0,0 L 0,16 M 32,16 L 32,32" stroke="#E2B699" strokeWidth={3} />
      </pattern>
      <radialGradient id="pend2" cx="0.5" cy="0" r="1"><stop offset="0" stopColor="#FFD48A" stopOpacity={0.45} /><stop offset="1" stopColor="#FFD48A" stopOpacity={0} /></radialGradient>
      <linearGradient id="street" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#F4D6A8" /><stop offset="1" stopColor="#E7B98A" /></linearGradient>
    </defs>
    <Room wall="#EFE3CC" side="#E4D3B5" ceil="#F3E9D7" floor="#E8D7B8" back={[300, 110, 1620, 690]} tiles={['#E8D7B8', '#C9876A']}>
      <rect x={300} y={400} width={1320} height={290} fill="url(#brick)" stroke={INK} strokeWidth={L} />
      <path d="M 300,400 L 1620,400" stroke="#7A4E33" strokeWidth={12} />
      {/* window on the left wall, street outside */}
      <path d="M 40,170 L 250,232 L 250,600 L 40,700 Z" {...st('#F1E9DA')} />
      <path d="M 58,192 L 234,246 L 234,588 L 58,676 Z" fill="url(#street)" stroke={INK} strokeWidth={Li} />
      <path d="M 70,420 L 120,400 L 120,640 L 70,665 Z M 130,380 L 190,366 L 190,610 L 130,636 Z" fill="#C9A27C" stroke={INK} strokeWidth={1.6} />
      <path d="M 146,246 L 146,632" stroke="#F1E9DA" strokeWidth={9} />
      {/* shelves with cups and jars, hanging plant */}
      <path d="M 360,250 L 760,250 M 360,330 L 760,330" stroke="#7A4E33" strokeWidth={10} strokeLinecap="round" />
      {[380, 440, 500, 560, 620, 680].map((x, i) => <g key={i}>
        <rect x={x} y={208} width={36} height={42} rx={5} {...st(['#F3E9D7', '#3E6F74', '#E7B65C', '#F3E9D7', '#C46A4C', '#9CB7C9'][i], Li)} />
        <path d={`M ${x + 6},${288} l 0,42 l 28,0 l 0,-42`} {...st(['#E7B65C', '#F3E9D7', '#C46A4C', '#9CB7C9', '#F3E9D7', '#3E6F74'][i], Li)} /></g>)}
      <g transform="translate(830,110)"><path d="M 0,0 L 0,90" stroke={INK} strokeWidth={2} />
        <path d="M -30,90 L 30,90 L 22,130 L -22,130 Z" {...st('#C46A4C', Li)} />
        {[-30, -10, 10, 30].map((x, i) => <path key={i} d={`M ${x * 0.6},128 C ${x},170 ${x * 1.2},200 ${x * 0.9},${230 + i * 12}`} stroke="#5E8A5A" strokeWidth={6} fill="none" strokeLinecap="round" />)}</g>
      {/* menu board (illegible chalk) */}
      <rect x={1080} y={150} width={460} height={210} rx={8} {...st('#2F4A3F')} />
      {[0, 1, 2, 3, 4].map(i => <path key={i} d={`M ${1110},${200 + i * 32} q 30,-6 60,0 t 60,0 t 50,0 M ${1440},${200 + i * 32} l 60,0`} stroke="#EDE6D6" strokeWidth={3} fill="none" opacity={0.85} />)}
      <path d="M 1460,170 l 40,0 l -6,26 l -28,0 Z M 1500,178 q 12,4 0,12" stroke="#EDE6D6" strokeWidth={3} fill="none" />
      {/* counter, espresso machine, pastry case */}
      <path d="M 960,470 L 1620,470 L 1620,690 L 960,690 Z" {...st('#7A4E33')} />
      <path d="M 940,452 L 1620,452 L 1620,476 L 940,476 Z" {...st('#5A3826')} />
      {[1000, 1150, 1300, 1450].map(x => <rect key={x} x={x} y={500} width={120} height={160} rx={6} fill="none" stroke="#5A3826" strokeWidth={4} />)}
      <rect x={1010} y={350} width={170} height={102} rx={10} {...st('#B9B8AE')} />
      <rect x={1030} y={366} width={130} height={30} rx={4} {...st('#8E8D84', Li)} />
      <path d="M 1060,396 l 0,26 M 1130,396 l 0,26" stroke={INK} strokeWidth={6} />
      <rect x={1046} y={426} width={30} height={24} rx={4} {...st('#F3E9D7', Li)} /><rect x={1116} y={426} width={30} height={24} rx={4} {...st('#F3E9D7', Li)} />
      <path d="M 1260,452 L 1260,370 L 1480,370 L 1480,452" fill="#DDEBF0" fillOpacity={0.5} stroke={INK} strokeWidth={L} />
      {[1290, 1340, 1390, 1440].map((x, i) => <ellipse key={x} cx={x} cy={438} rx={20} ry={11} {...st(['#E7B65C', '#C46A4C', '#D9A06A', '#E7B65C'][i], Li)} />)}
      {[1300, 1360, 1420].map((x, i) => <circle key={x} cx={x} cy={404} r={14} {...st(['#D9A06A', '#E7B65C', '#C46A4C'][i], Li)} />)}
      {/* pendant lamps */}
      {[700, 1100, 1450].map((x, i) => <g key={x}><path d={`M ${x},0 L ${x},${120 + i * 6}`} stroke={INK} strokeWidth={2.4} />
        <path d={`M ${x - 40},${170 + i * 6} L ${x + 40},${170 + i * 6} L ${x + 16},${120 + i * 6} L ${x - 16},${120 + i * 6} Z`} {...st('#2E2B2A')} />
        <ellipse cx={x} cy={172 + i * 6} rx={18} ry={6} fill="#FFE2A6" stroke={INK} strokeWidth={1.6} />
        <ellipse cx={x} cy={300 + i * 6} rx={170} ry={180} fill="url(#pend2)" /></g>)}
      {/* a background table with its own life */}
      <g transform="translate(560,720)">
        <path d="M -12,0 L -12,-150 L 12,-150 L 12,0" {...st('#2E2B2A', Li)} />
        <ellipse cx={0} cy={-150} rx={110} ry={22} {...st('#D9B98A')} />
        <rect x={-30} y={-180} width={60} height={34} rx={4} {...st('#5E6A7A', Li)} /><path d="M -34,-148 L 34,-148" stroke={INK} strokeWidth={3} />
        <rect x={40} y={-176} width={22} height={26} rx={4} {...st('#F3E9D7', Li)} />
      </g>
    </Room>
  </g>
);

/** foreground café table (drawn over seated characters) */
export const CafeTable: React.FC<{x: number; y: number}> = ({x, y}) => (
  <g transform={`translate(${x},${y})`}>
    <path d="M -20,40 L -20,330 L 20,330 L 20,40 Z" {...st('#2E2B2A')} />
    <path d="M -90,330 L 90,330" stroke={INK} strokeWidth={10} strokeLinecap="round" />
    <ellipse cx={0} cy={0} rx={330} ry={62} {...st('#D9B98A')} />
    <path d="M -330,0 C -330,30 330,30 330,0 L 330,16 C 330,60 -330,60 -330,16 Z" {...st('#B8925F')} />
    <g transform="translate(-150,-30)"><rect x={-26} y={-44} width={52} height={50} rx={7} {...st('#F3E9D7')} /><path d="M 26,-30 q 22,2 0,24" stroke={INK} strokeWidth={L} fill="#F3E9D7" />
      <path d="M -8,-60 q -6,-12 4,-22 M 8,-62 q -6,-12 4,-22" stroke="#CDBFA4" strokeWidth={3} fill="none" /></g>
    <g transform="translate(140,-26)"><rect x={-26} y={-44} width={52} height={50} rx={7} {...st('#3E6F74')} /><path d="M -26,-30 q -22,2 0,24" stroke={INK} strokeWidth={L} fill="#3E6F74" /></g>
    <ellipse cx={0} cy={-6} rx={64} ry={16} {...st('#F7F0E2')} />
    <path d="M -36,-14 C -26,-36 22,-38 34,-14 C 20,-8 -22,-8 -36,-14 Z" {...st('#E7B65C')} />
    <path d="M -18,-24 l 6,10 M 0,-28 l 2,12 M 16,-24 l -4,10" stroke="#B9873E" strokeWidth={2.4} />
  </g>
);

export const Chair: React.FC<{x: number; y: number; flip?: boolean}> = ({x, y, flip}) => (
  <g transform={`translate(${x},${y}) scale(${flip ? -1 : 1},1)`}>
    <path d="M -70,-260 C -70,-300 70,-300 70,-260 L 64,-60 L -64,-60 Z" {...st('#7A4E33')} />
    <path d="M -50,-250 C -50,-276 50,-276 50,-250 L 46,-80 L -46,-80 Z" {...st('#946A48', Li)} />
  </g>
);
