import React from 'react';
import {Design, INK, LWi} from './rig';

/** Asha — about 30. Calm, observant, a little self-critical; the one who replays things.
 *  Silhouette: side-swept wavy shoulder-length hair, gold hoops, rust cardigan, slim build. */
export const ASHA2: Design = {
  id: 'asha',
  skin: '#C08259', skinShade: '#9B6141', lips: '#7A3A2E', hair: '#2B1C17', hairShade: '#45302A', brows: '#2B1C17', iris: '#4A2C1B',
  top: '#B85C3E', topShade: '#934530', inner: '#F0E5D0', pants: '#3D4B6B', pantsShade: '#2E3A55', shoes: '#ECE5D8', sleeve: 'long',
  shoulderW: 118, hipW: 110, torsoL: 164, armW: 29, legW: 38, headW: 104, headH: 124, jaw: 'oval', lashes: true, earring: true,
  hairBack: (t) => {
    const o = -t * 7;
    return <g>
      <path d={`M ${o - 60},-14 C ${o - 66},-60 ${o - 30},-82 ${o + 4},-80 C ${o + 44},-80 ${o + 68},-52 ${o + 62},-14
        C ${o + 70},12 ${o + 72},44 ${o + 64},70 C ${o + 56},82 ${o + 44},72 ${o + 38},82 C ${o + 30},90 ${o + 18},80 ${o + 12},76
        L ${o - 14},76 C ${o - 22},84 ${o - 36},86 ${o - 44},76 C ${o - 54},82 ${o - 66},74 ${o - 66},58 C ${o - 72},30 ${o - 66},6 ${o - 60},-14 Z`}
            fill={ASHA2.hair} stroke={INK} strokeWidth={4.2} strokeLinejoin="round" />
      <path d={`M ${o + 50},30 C ${o + 56},48 ${o + 54},62 ${o + 46},70 M ${o - 52},34 C ${o - 58},50 ${o - 54},64 ${o - 46},72`}
            stroke={ASHA2.hairShade} strokeWidth={3} fill="none" strokeLinecap="round" />
    </g>;
  },
  hairFront: (t) => {
    const o = t * 9;
    return <g>
      <path d={`M ${o - 54},-2 C ${o - 64},-50 ${o - 24},-76 ${o + 8},-74 C ${o + 42},-72 ${o + 62},-48 ${o + 56},-8
        C ${o + 50},-30 ${o + 38},-46 ${o + 18},-52 C ${o + 2},-38 ${o - 22},-24 ${o - 44},-14 C ${o - 48},-10 ${o - 52},-6 ${o - 54},-2 Z`}
            fill={ASHA2.hair} stroke={INK} strokeWidth={4.2} strokeLinejoin="round" />
      <path d={`M ${o + 14},-70 C ${o + 4},-58 ${o - 14},-44 ${o - 34},-32 M ${o + 24},-66 C ${o + 38},-58 ${o + 48},-44 ${o + 52},-26`}
            stroke={ASHA2.hairShade} strokeWidth={2.6} fill="none" strokeLinecap="round" />
      <path d={`M ${o - 30},-56 C ${o - 16},-66 ${o + 4},-70 ${o + 20},-66`} stroke="#6A4A3E" strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.7} />
    </g>;
  },
  backHair: () => <g>
    <path d="M -60,-14 C -66,-60 -30,-82 4,-80 C 44,-80 68,-52 62,-14 C 70,12 72,44 64,70 C 56,82 44,72 38,82 C 30,90 18,80 12,76 L -14,76 C -22,84 -36,86 -44,76 C -54,82 -66,74 -66,58 C -72,30 -66,6 -60,-14 Z"
          fill="#2B1C17" stroke={INK} strokeWidth={4.2} strokeLinejoin="round" />
    <path d="M -30,-60 C -40,-20 -38,30 -30,64 M 0,-76 C -6,-30 -4,30 2,72 M 30,-64 C 40,-20 40,30 32,66" stroke="#45302A" strokeWidth={3} fill="none" strokeLinecap="round" />
  </g>,
  torsoDetail: (bt) => {
    const o = bt * 8;
    return <g>
      <path d={`M ${o - 20},2 L ${o - 4},96 L ${o + 14},96 L ${o + 24},2 Z`} fill={ASHA2.inner} stroke={INK} strokeWidth={LWi} strokeLinejoin="round" />
      <path d={`M ${o - 24},2 C ${o - 14},40 ${o - 10},90 ${o - 8},168 M ${o + 28},2 C ${o + 20},40 ${o + 18},90 ${o + 18},168`}
            stroke={INK} strokeWidth={LWi} fill="none" />
      <path d={`M ${o - 14},8 Q ${o + 2},18 ${o + 18},8`} stroke={INK} strokeWidth={LWi} fill="none" />
      {[60, 100, 140].map(y => <circle key={y} cx={o - 14} cy={y} r={3.2} fill="#E7C9A0" stroke={INK} strokeWidth={1.6} />)}
    </g>;
  },
};

/** Kabir — about 32. Warm, easy laugh, talks with his hands.
 *  Silhouette: broad shoulders, short curly hair, trimmed beard, rolled navy overshirt, no glasses. */
const curlTop = (o: number) => {
  let d = `M ${o - 56},-6 C ${o - 62},-26 ${o - 58},-46 ${o - 48},-58 `;
  const pts = [[-48, -58], [-36, -72], [-20, -78], [-2, -82], [16, -80], [32, -74], [46, -62], [54, -46]];
  for (let i = 1; i < pts.length; i++) {
    const [x0, y0] = pts[i - 1], [x1, y1] = pts[i];
    d += `Q ${o + (x0 + x1) / 2 + (y0 + y1) / 2 * 0.05},${(y0 + y1) / 2 - 9} ${o + x1},${y1} `;
  }
  return d + `C ${o + 60},-30 ${o + 58},-14 ${o + 56},-4 C ${o + 50},-26 ${o + 34},-40 ${o + 10},-42 C ${o - 16},-42 ${o - 40},-30 ${o - 56},-6 Z`;
};
export const KABIR2: Design = {
  id: 'kabir',
  skin: '#93603F', skinShade: '#744A2F', lips: '#5E3226', hair: '#1E1614', hairShade: '#3A2A24', brows: '#1E1614', iris: '#33200F',
  top: '#2E4566', topShade: '#22344E', inner: '#F1ECE2', pants: '#A38C68', pantsShade: '#86714F', shoes: '#5A3B2A', sleeve: 'rolled',
  shoulderW: 140, hipW: 118, torsoL: 172, armW: 34, legW: 42, headW: 110, headH: 122, jaw: 'square',
  hairBack: () => null,
  backHair: () => <g>
    <path d="M -54,4 C -62,-30 -52,-66 -20,-76 C 6,-84 40,-76 52,-56 C 62,-36 60,-10 54,6 C 40,16 -40,16 -54,4 Z" fill="#1E1614" stroke={INK} strokeWidth={4.2} strokeLinejoin="round" />
    <path d="M -30,-50 q 6,-6 12,0 M -4,-62 q 6,-6 12,0 M 22,-52 q 6,-6 12,0 M -16,-30 q 6,-5 11,0 M 12,-30 q 6,-5 11,0" stroke="#3A2A24" strokeWidth={2.4} fill="none" strokeLinecap="round" />
  </g>,
  hairFront: (t) => {
    const o = t * 8;
    return <g>
      <path d={curlTop(o)} fill={KABIR2.hair} stroke={INK} strokeWidth={4.2} strokeLinejoin="round" />
      <path d={`M ${o - 30},-62 q 6,-6 12,0 M ${o - 4},-70 q 6,-6 12,0 M ${o + 22},-64 q 6,-6 12,0 M ${o - 14},-54 q 6,-5 11,0 M ${o + 12},-54 q 6,-5 11,0`}
            stroke={KABIR2.hairShade} strokeWidth={2.4} fill="none" strokeLinecap="round" />
    </g>;
  },
  beard: (t) => {
    const o = t * 8;
    return <g>
      <path d={`M ${o - 54},8 C ${o - 52},40 ${o - 30},60 ${o + 2},62 C ${o + 34},60 ${o + 54},40 ${o + 56},8
        C ${o + 50},24 ${o + 40},34 ${o + 26},38 C ${o + 16},30 ${o - 12},30 ${o - 22},38 C ${o - 38},34 ${o - 50},24 ${o - 54},8 Z`}
            fill={KABIR2.hair} stroke={INK} strokeWidth={2.8} strokeLinejoin="round" />
      <path d={`M ${o + t * 5 - 16},28 Q ${o + t * 5},20 ${o + t * 5 + 16},28 Q ${o + t * 5},25 ${o + t * 5 - 16},28 Z`} fill={KABIR2.hair} stroke={INK} strokeWidth={2.2} />
    </g>;
  },
  torsoDetail: (bt) => {
    const o = bt * 8;
    return <g>
      <path d={`M ${o - 22},2 L ${o - 4},40 L ${o + 16},40 L ${o + 30},2 Z`} fill={KABIR2.inner} stroke={INK} strokeWidth={LWi} strokeLinejoin="round" />
      <path d={`M ${o - 26},0 L ${o - 4},44 L ${o - 2},176 M ${o + 34},0 L ${o + 16},44 L ${o + 14},176`} stroke={INK} strokeWidth={LWi} fill="none" />
      <path d={`M ${o - 26},0 L ${o - 40},22 L ${o - 14},30 Z M ${o + 34},0 L ${o + 48},22 L ${o + 24},30 Z`} fill={KABIR2.topShade} stroke={INK} strokeWidth={LWi} strokeLinejoin="round" />
      <rect x={o + 26} y={64} width={26} height={22} rx={3} fill="none" stroke={INK} strokeWidth={LWi} />
    </g>;
  },
};
