import React from 'react';
import {C} from '../brand';
import {Expr, Head, Look} from './Head';

/* ── identities ────────────────────────────────────────────────────────────────────────────────────────────────
 * Asha  — about 30, Indian; shoulder-length dark wavy hair with a side part, small gold studs; calm, observant.
 * Kabir — about 32, Indian; short textured hair, trimmed beard, thin dark glasses; warm, easy laugh.
 * Adult proportions (≈ 7 heads tall), restrained features, no oversized eyes: adult, not childish.          */
export const ASHA: Look = {skin: '#B47C57', skinShade: '#8C5A3D', skinLight: '#D6A27A', lips: '#6E3A2E', hair: '#1A1311',
  hairLight: '#5A3A2A', brows: '#1C1310', iris: '#3B2416'};
export const KABIR: Look = {skin: '#9A6646', skinShade: '#744A31', skinLight: '#BE8A64', lips: '#5E3226', hair: '#151010',
  hairLight: '#4A3426', brows: '#151010', iris: '#2E1C12'};

export const OUTFIT = {
  ashaCafe: {main: '#2F5C5A', trim: '#244947', inner: '#E8DCC6'},      // deep teal cardigan over a cream top
  ashaNight: {main: '#6D6170', trim: '#5A4F5D', inner: '#6D6170'},     // soft mauve-grey sleep tee
  kabirCafe: {main: '#4C5140', trim: '#3C4033', inner: '#E2D5BC'},     // olive jacket, cream shirt
  kabirHome: {main: '#E2D5BC', trim: '#CDBFA4', inner: '#E2D5BC'},     // same evening, jacket off, sleeves rolled
};

const ashaHairBack = (look: Look, spread = false) => (
  <g>
    <path d={spread
      ? 'M -40,-24 C -52,-64 6,-78 34,-56 C 52,-42 60,-12 52,8 C 60,30 50,56 30,70 C 4,88 -40,86 -62,64 C -80,44 -70,6 -56,-10 C -50,-16 -44,-18 -40,-24 Z'
      : 'M -40,-20 C -46,-60 2,-72 30,-54 C 47,-42 52,-20 47,-3 C 52,20 46,46 32,64 C 18,82 -12,86 -32,78 C -52,68 -54,40 -48,16 C -45,0 -43,-10 -40,-20 Z'}
          fill={look.hair} />
    <path d="M -30,40 C -26,56 -14,70 2,76" stroke={look.hairLight} strokeWidth={2} fill="none" opacity={0.45} />
    <path d="M 40,10 C 44,30 38,48 28,60" stroke={look.hairLight} strokeWidth={1.8} fill="none" opacity={0.35} />
    <path d="M 38,-30 C 52,-14 54,14 46,40 C 44,26 43,8 40,-6 Z" fill={look.hair} />
  </g>
);
const ashaHairFront = (look: Look) => (
  <g>
    {/* side part at the crown; the main sweep falls across the forehead to the back temple */}
    <path d="M 6,-57 C -12,-56 -30,-44 -37,-24 C -39,-16 -39,-8 -37,-2 C -33,-14 -26,-26 -14,-33 C -4,-38 4,-42 8,-50 Z" fill={look.hair} />
    <path d="M 6,-57 C 24,-57 40,-46 45,-28 C 46.5,-22 46,-16 44,-12 C 40,-26 30,-38 14,-44 C 10,-46 7,-50 6,-57 Z" fill={look.hair} />
    <path d="M 8,-50 C 0,-41 -14,-34 -24,-26 C -18,-36 -6,-46 8,-50 Z" fill={look.hair} />
    {/* loose strands at the front cheek and temple */}
    <path d="M -36,-4 C -38,8 -37,18 -34,26" stroke={look.hair} strokeWidth={3} fill="none" strokeLinecap="round" />
    <path d="M 6,-56 C 20,-54 34,-46 40,-34" stroke={look.hairLight} strokeWidth={2} fill="none" opacity={0.55} />
    <path d="M 4,-54 C -10,-52 -24,-44 -31,-30" stroke={look.hairLight} strokeWidth={1.6} fill="none" opacity={0.45} />
    <path d="M 7,-56 L 8,-50" stroke={look.hairLight} strokeWidth={1.2} opacity={0.6} />
  </g>
);
const kabirHairBack = (look: Look) => (
  <path d="M -38,-14 C -42,-40 -26,-56 -6,-58 C -20,-46 -30,-30 -34,-10 C -36,2 -36,8 -33,14 C -37,8 -39,-2 -38,-14 Z" fill={look.hair} />
);
const kabirHairFront = (look: Look) => (
  <g>
    <path d="M -38,-12 C -42,-44 -18,-64 10,-63 C 34,-62 50,-46 47,-22 C 43,-32 34,-38 22,-38 C 8,-39 -10,-34 -24,-22 C -29,-17 -33,-8 -38,-12 Z"
          fill={look.hair} />
    <path d="M -24,-50 C -10,-60 10,-62 28,-54" stroke={look.hairLight} strokeWidth={2.4} fill="none" opacity={0.45} />
    <path d="M 22,-38 C 30,-36 38,-32 44,-24" stroke={look.hairLight} strokeWidth={1.4} fill="none" opacity={0.4} />
  </g>
);
const kabirBeard = (look: Look) => (
  <g clipPath="url(#beardclip)">
    <clipPath id="beardclip"><path d="M -2,-52 C 24,-52 41,-37 42,-16 C 42.5,-8 40.5,-3 41.5,3 C 43.5,9 47.5,13 47.5,16.5 C 47,19.5 43,20.5 40,21 C 39.5,27 37,33 33.5,38 C 28,45.5 20,51 9,53 C 1,55 -9,52 -17,46 C -31,36 -38,20 -38,-6 C -38,-34 -26,-52 -2,-52 Z" /></clipPath>
    <path d="M -33,12 C -30,34 -12,51 9,55 C 23,51 34,41 39,27 L 35,25 C 30,34 22,40 13,41 C 3,42 -7,37 -15,28 C -21,22 -27,17 -33,12 Z"
          fill={look.hair} opacity={0.92} />
    <path d="M 4,40 C 8,46 14,47 19,42 L 21,47 C 15,52 8,52 3,46 Z" fill={look.hair} opacity={0.92} />
    <path d="M 9,25.5 Q 18,22 28,25 Q 18,27.5 9,25.5 Z" fill={look.hair} />
  </g>
);
const kabirGlasses = (
  <g fill="none" stroke="#2A2220" strokeWidth={2.1}>
    <rect x={-13} y={-10} width={23} height={15} rx={5} fill="#FFFFFF" fillOpacity={0.05} />
    <rect x={17} y={-11} width={15} height={14} rx={4.5} fill="#FFFFFF" fillOpacity={0.05} />
    <path d="M 10,-5 Q 13.5,-8 17,-5" />
    <path d="M -13,-5 L -27,-2" />
  </g>
);

export type CharProps = {e: Expr; blink: number; uid: string; light?: 'front' | 'back' | 'left' | 'right'; shade?: number; rim?: string};

export const AshaHead: React.FC<CharProps & {spread?: boolean}> = ({e, blink, uid, light, shade, rim, spread}) => (
  <Head uid={uid} look={ASHA} e={e} blink={blink} light={light} shade={shade} rimColor={rim} earring
        hairBack={ashaHairBack(ASHA, spread)} hairFront={ashaHairFront(ASHA)} />
);
export const KabirHead: React.FC<CharProps> = ({e, blink, uid, light, shade, rim}) => (
  <Head uid={uid} look={KABIR} e={e} blink={blink} light={light} shade={shade} rimColor={rim}
        hairBack={kabirHairBack(KABIR)} hairFront={kabirHairFront(KABIR)} beard={kabirBeard(KABIR)} glasses={kabirGlasses} />
);

/* ── upper body (¾, facing +x): torso, collar, sleeves. Arms are posed per scene. ── */
export const Torso: React.FC<{o: {main: string; trim: string; inner: string}; breath: number; broad?: number}> = ({o, breath, broad = 1.25}) => (
  <g transform={`scale(${broad},1)`}>
    <path d={`M -64,${76 - breath} C -44,${62 - breath} 32,${62 - breath} 56,${74 - breath} C 70,82 76,118 78,190 L -82,190 C -80,118 -76,86 -64,${76 - breath} Z`}
          fill={o.main} />
    <path d={`M -16,${66 - breath} L 2,${100 - breath} L 18,${66 - breath} Z`} fill={o.inner} />
    <path d={`M -18,${66 - breath} L 2,${104 - breath} L 20,${66 - breath}`} stroke={o.trim} strokeWidth={4} fill="none" />
    <path d={`M -60,${80 - breath} C -66,110 -66,150 -62,190`} stroke={o.trim} strokeWidth={3} fill="none" opacity={0.6} />
  </g>
);

export const Hand: React.FC<{look: Look; x: number; y: number; r?: number; s?: number}> = ({look, x, y, r = 0, s = 1}) => (
  <g transform={`translate(${x},${y}) rotate(${r}) scale(${s})`}>
    <path d="M -9,-7 C -2,-11 9,-9 12,-3 C 14,3 10,9 3,10 C -4,11 -11,6 -11,0 Z" fill={look.skin} />
    <path d="M 2,-8 C 8,-10 14,-8 15,-4" stroke={look.skinShade} strokeWidth={1.6} fill="none" />
    <path d="M -2,4 C 3,6 8,5 10,2" stroke={look.skinShade} strokeWidth={1.3} fill="none" opacity={0.7} />
  </g>
);

/** Back view (cinema seat): head, hair and shoulders only, as a rim-lit silhouette. */
export const AshaBack: React.FC<{rim: string; glow: number}> = ({rim, glow}) => (
  <g>
    <path d="M -70,120 C -60,80 -30,66 0,66 C 30,66 60,80 70,120 L 70,180 L -70,180 Z" fill="#1A2233" />
    <path d="M -36,-6 C -44,-50 40,-50 36,-6 C 42,24 38,52 26,66 C 10,76 -12,76 -26,66 C -38,52 -42,24 -36,-6 Z" fill="#120E0D" />
    <path d="M -36,-6 C -44,-50 40,-50 36,-6" stroke={rim} strokeWidth={3} fill="none" opacity={0.35 + 0.3 * glow} />
    <path d="M -62,92 C -50,76 -30,68 -10,67" stroke={rim} strokeWidth={2.5} fill="none" opacity={0.3 + 0.3 * glow} />
  </g>
);
