import React from 'react';
import {C} from '../brand';

/**
 * Reusable ¾-view head rig (facing +x). Units: head ≈ 105 tall, centred near (0,0).
 * Every part is a vector shape; expressions are numbers, so any face can be animated smoothly.
 */
export type Expr = {
  brow: number;      // 0 neutral … 1 worried (inner ends up)   … -1 lowered/stern
  lid: number;       // 0 open … 1 closed (blinks are added on top)
  smile: number;     // -1 tight/cringe … 0 neutral … 1 smile
  open: number;      // mouth openness 0…1 (talking / laughing)
  gaze: [number, number]; // -1…1 (x: back…forward, y: up…down)
  squint?: number;   // lower-lid raise 0…1 (laughing, suspicion)
};
export const EXPR: Record<string, Expr> = {
  neutral: {brow: 0, lid: 0.12, smile: 0.05, open: 0, gaze: [0.3, 0]},
  soft: {brow: 0.05, lid: 0.18, smile: 0.45, open: 0, gaze: [0.3, 0.1]},
  smile: {brow: 0.1, lid: 0.2, smile: 0.85, open: 0.05, gaze: [0.4, 0], squint: 0.35},
  laugh: {brow: 0.25, lid: 0.35, smile: 1, open: 0.55, gaze: [0.2, 0.2], squint: 0.7},
  worry: {brow: 0.9, lid: 0.05, smile: -0.15, open: 0, gaze: [0.5, -0.4]},
  cringe: {brow: 0.75, lid: 0.45, smile: -0.8, open: 0, gaze: [-0.2, 0.4]},
  cold: {brow: -0.7, lid: 0.32, smile: -0.35, open: 0, gaze: [0.6, 0], squint: 0.45},
};
export const mixExpr = (a: Expr, b: Expr, k: number): Expr => ({
  brow: a.brow + (b.brow - a.brow) * k, lid: a.lid + (b.lid - a.lid) * k, smile: a.smile + (b.smile - a.smile) * k,
  open: a.open + (b.open - a.open) * k, squint: (a.squint ?? 0) + ((b.squint ?? 0) - (a.squint ?? 0)) * k,
  gaze: [a.gaze[0] + (b.gaze[0] - a.gaze[0]) * k, a.gaze[1] + (b.gaze[1] - a.gaze[1]) * k],
});

export type Look = {
  skin: string; skinShade: string; skinLight: string; lips: string; hair: string; hairLight: string;
  brows: string; iris: string;
};

const HEAD = 'M -2,-52 C 24,-52 41,-37 42,-16 C 42.5,-8 40.5,-3 41.5,3 C 43.5,9 47.5,13 47.5,16.5 C 47,19.5 43,20.5 40,21 C 39.5,27 37,33 33.5,38 C 28,45.5 20,51 9,53 C 1,55 -9,52 -17,46 C -31,36 -38,20 -38,-6 C -38,-34 -26,-52 -2,-52 Z';

const almond = (cx: number, cy: number, w: number, h: number) =>
  `M ${cx - w / 2},${cy} C ${cx - w / 4},${cy - h} ${cx + w / 4},${cy - h} ${cx + w / 2},${cy - h * 0.15} ` +
  `C ${cx + w / 4},${cy + h * 0.75} ${cx - w / 4},${cy + h * 0.75} ${cx - w / 2},${cy} Z`;

const Eye: React.FC<{id: string; cx: number; cy: number; w: number; h: number; e: Expr; blink: number; look: Look; near: boolean}> =
  ({id, cx, cy, w, h, e, blink, look, near}) => {
    const lid = Math.min(1, e.lid + blink * (1 - e.lid));
    if (lid > 0.88) {
      // closed: a soft downward arc with a lash line
      return <path d={`M ${cx - w / 2},${cy} Q ${cx},${cy + h * 0.55} ${cx + w / 2},${cy - h * 0.1}`} stroke={C.ink}
                   strokeWidth={near ? 2.4 : 2} fill="none" strokeLinecap="round" />;
    }
    const gx = e.gaze[0] * w * 0.2, gy = e.gaze[1] * h * 0.28;
    const top = cy - h + lid * h * 1.65;          // upper lid edge
    const sq = (e.squint ?? 0) * h * 0.55;        // lower lid raise
    return (
      <g>
        <clipPath id={id}><path d={almond(cx, cy, w, h)} /></clipPath>
        <path d={almond(cx, cy, w, h)} fill="#EFE6D6" />
        <g clipPath={`url(#${id})`}>
          <circle cx={cx + gx} cy={cy + gy} r={near ? 3.9 : 3.3} fill={look.iris} />
          <circle cx={cx + gx} cy={cy + gy} r={near ? 1.9 : 1.6} fill="#120B08" />
          <circle cx={cx + gx - 1.1} cy={cy + gy - 1.2} r={0.9} fill="#FFF6E8" opacity={0.9} />
          <rect x={cx - w} y={cy - h * 2} width={w * 2} height={top - (cy - h * 2)} fill={look.skin} />
          <rect x={cx - w} y={cy + h * 0.75 - sq} width={w * 2} height={h * 2} fill={look.skin} />
          <rect x={cx - w} y={top} width={w * 2} height={1.6} fill={look.skinShade} opacity={0.5} />
        </g>
        <path d={`M ${cx - w / 2 - 0.5},${cy + 0.2} C ${cx - w / 4},${top - (h - (cy - top)) * 0.15} ${cx + w / 4},${top} ${cx + w / 2 + 0.5},${Math.max(top + h * 0.35, cy - h * 0.2)}`}
              stroke={C.ink} strokeWidth={near ? 2.5 : 2.1} fill="none" strokeLinecap="round" />
        {near && <path d={`M ${cx + w / 2},${cy - h * 0.25} l 2.6,-1.8`} stroke={C.ink} strokeWidth={1.6} strokeLinecap="round" />}
      </g>
    );
  };

const Brow: React.FC<{x1: number; y1: number; x2: number; y2: number; inner: 'start' | 'end'; e: Expr; color: string; thick: number}> =
  ({x1, y1, x2, y2, inner, e, color, thick}) => {
    const up = Math.max(0, e.brow) * 4.5, down = Math.max(0, -e.brow) * 3;
    const [ix, iy, ox, oy] = inner === 'end' ? [x2, y2, x1, y1] : [x1, y1, x2, y2];
    const iY = iy - up + down * 1.4, oY = oy + up * 0.25 - down * 0.3;
    const mx = (ix + ox) / 2, my = (iY + oY) / 2 - 2.2 - up * 0.15;
    return <path d={`M ${ox},${oY} Q ${mx},${my} ${ix},${iY} L ${ix},${iY + thick * 0.75} Q ${mx},${my + thick} ${ox},${oY + thick * 0.45} Z`}
                 fill={color} />;
  };

const Mouth: React.FC<{e: Expr; look: Look; uid: string}> = ({e, look, uid}) => {
  const cx = 18, cy = 31, w = 16;
  const s = e.smile, o = e.open;
  const lx = cx - w / 2 - Math.max(0, s) * 1, rx = cx + w / 2 + Math.max(0, s) * 1.5;
  const cornerY = cy - s * 3.2;
  if (o > 0.06) {
    const hgt = 1.5 + o * 7.5;
    return (
      <g>
        <path d={`M ${lx},${cornerY} Q ${cx},${cy - 1.5 - s} ${rx},${cornerY - 0.5} Q ${cx + 1},${cy + hgt + Math.max(0, s) * 2} ${lx},${cornerY} Z`} fill="#3A1A16" />
        <clipPath id={`${uid}-m`}><path d={`M ${lx},${cornerY} Q ${cx},${cy - 1.5 - s} ${rx},${cornerY - 0.5} Q ${cx + 1},${cy + hgt + Math.max(0, s) * 2} ${lx},${cornerY} Z`} /></clipPath>
        <rect x={lx} y={cy - 4} width={rx - lx} height={2.6 + o * 1.2} fill="#EDE3D2" clipPath={`url(#${uid}-m)`} opacity={0.9} />
        <path d={`M ${lx},${cornerY} Q ${cx},${cy - 1.5 - s} ${rx},${cornerY - 0.5}`} stroke={look.lips} strokeWidth={1.4} fill="none" />
      </g>
    );
  }
  if (s < -0.4) {   // cringe / tight: flat, one corner pulled back
    return <path d={`M ${lx + 1},${cy + 0.5} Q ${cx},${cy + 0.8} ${rx},${cy - 1 + s * 1.2}`} stroke={look.lips} strokeWidth={2.4}
                 fill="none" strokeLinecap="round" />;
  }
  return (
    <g>
      <path d={`M ${lx},${cornerY} Q ${cx},${cy + 1 + s * 2.6} ${rx},${cornerY - 0.6}`} stroke={look.lips} strokeWidth={2.3}
            fill="none" strokeLinecap="round" />
      <path d={`M ${cx - 4},${cy + 4.5} Q ${cx + 1},${cy + 6} ${cx + 5},${cy + 4.2}`} stroke={look.skinShade} strokeWidth={1.6}
            fill="none" opacity={0.55} strokeLinecap="round" />
    </g>
  );
};

export type HeadProps = {
  uid: string; look: Look; e: Expr; blink: number;
  hairBack?: React.ReactNode; hairFront?: React.ReactNode; beard?: React.ReactNode; glasses?: React.ReactNode;
  earring?: boolean; light?: 'front' | 'back' | 'left' | 'right'; shade?: number; rimColor?: string;
};

/** The head: draw order = back hair, neck, ear, head, shading, features, beard, front hair, glasses. */
export const Head: React.FC<HeadProps> = ({uid, look, e, blink, hairBack, hairFront, beard, glasses, earring, light = 'front',
                                           shade = 0.45, rimColor}) => {
  const gid = `${uid}-shade`;
  const dir = light === 'left' ? ['100%', '0%'] : light === 'right' ? ['0%', '100%'] : light === 'back' ? ['0%', '100%'] : ['0%', '60%'];
  return (
    <g>
      {hairBack}
      <path d="M -14,38 L -15,80 Q -2,87 12,80 L 12,42 Z" fill={look.skinShade} />
      <ellipse cx={-24} cy={4} rx={6.5} ry={10.5} fill={look.skin} />
      <path d="M -24,-2 Q -20,4 -24,11" stroke={look.skinShade} strokeWidth={2} fill="none" />
      {earring && <circle cx={-25} cy={14} r={1.6} fill={C.lamp} />}
      <path d={HEAD} fill={look.skin} />
      <defs>
        <linearGradient id={gid} x1={dir[0]} y1="0%" x2={dir[1]} y2="0%">
          <stop offset="0%" stopColor={C.night} stopOpacity={shade} />
          <stop offset="55%" stopColor={C.night} stopOpacity={shade * 0.15} />
          <stop offset="100%" stopColor={C.night} stopOpacity={0} />
        </linearGradient>
        <clipPath id={`${uid}-head`}><path d={HEAD} /></clipPath>
      </defs>
      <g clipPath={`url(#${uid}-head)`}>
        <ellipse cx={30} cy={17} rx={9} ry={6} fill={C.ember} opacity={0.18} />
        <path d="M -40,30 C -10,58 30,62 50,30 L 50,70 L -40,70 Z" fill={look.skinShade} opacity={0.35} />
        <rect x={-50} y={-60} width={100} height={120} fill={`url(#${gid})`} />
        {rimColor && <path d={HEAD} fill="none" stroke={rimColor} strokeWidth={5} opacity={0.5} transform="translate(-2,0)" />}
      </g>
      <Eye id={`${uid}-e1`} cx={-2} cy={-2} w={15} h={6.2} e={e} blink={blink} look={look} near />
      <Eye id={`${uid}-e2`} cx={24} cy={-3} w={11} h={5.6} e={e} blink={blink} look={look} near={false} />
      <Brow x1={-13} y1={-14} x2={8} y2={-17} inner="end" e={e} color={look.brows} thick={3.6} />
      <Brow x1={17} y1={-18} x2={32} y2={-16} inner="start" e={e} color={look.brows} thick={3.1} />
      <path d="M 37.5,17.5 Q 40,19.5 43,18.5" stroke={look.skinShade} strokeWidth={1.8} fill="none" strokeLinecap="round" />
      <path d="M 36,-2 C 38,5 42,10 45,14" stroke={look.skinShade} strokeWidth={1.4} fill="none" opacity={0.5} strokeLinecap="round" />
      <path d="M 4,8 C 10,12 18,12 24,9" stroke={look.skinLight} strokeWidth={3} fill="none" opacity={0.18} strokeLinecap="round" />
      {beard}
      <Mouth e={e} look={look} uid={uid} />
      {hairFront}
      {glasses}
    </g>
  );
};
