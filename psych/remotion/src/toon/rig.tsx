/**
 * CS Vault "toon" rig v2 — outlined 2D cartoon characters with a real skeleton.
 *
 *  - full-body forward kinematics: lean, head tilt/turn/nod, shoulders + elbows, hips + knees, feet
 *  - head turns (−1 … 0 … 1): facial features, ears, hair and beard slide around the head (classic cartoon turn)
 *  - articulated hands (relaxed, open, wave, point, fist, hold, chin, phone)
 *  - expressive face: eyes (gaze, lids, blinks), brows, mouth shapes, blush
 *  - poses are plain objects, so they blend: walking, sitting and gestures are interpolations between poses
 *
 * Units: a standing adult is ≈ 520 units tall; origin = pelvis centre; +y is down.
 */
import React from 'react';

export const INK = '#2A1F1B';
export const LW = 4.2;            // outer line weight
export const LWi = 2.6;           // inner line weight

export type HandKind = 'relaxed' | 'open' | 'wave' | 'point' | 'fist' | 'hold' | 'chin' | 'phone' | 'thumbsup';
export type Face = {
  brow: number;        // −1 lowered/angry … 0 … 1 raised/worried
  browTilt: number;    // −1 angry (inner down) … 1 sad/worried (inner up)
  browAsym?: number;   // one brow raised (thinking/sceptical)
  lid: number;         // 0 open … 1 closed
  lower?: number;      // lower-lid raise (smiling eyes) 0…1
  gaze: [number, number];
  mouth: 'neutral' | 'smile' | 'grin' | 'laugh' | 'frown' | 'o' | 'cringe' | 'talk' | 'side' | 'tight';
  open?: number;       // for 'talk' (0…1)
  blush?: number;
};
export const FACES: Record<string, Face> = {
  neutral: {brow: 0, browTilt: 0, lid: 0.08, gaze: [0, 0], mouth: 'neutral'},
  happy: {brow: 0.2, browTilt: 0.1, lid: 0.1, lower: 0.35, gaze: [0, 0], mouth: 'smile'},
  laugh: {brow: 0.45, browTilt: 0.25, lid: 0.55, lower: 0.6, gaze: [0, 0.2], mouth: 'laugh'},
  worried: {brow: 0.55, browTilt: 1, lid: 0, gaze: [0, 0], mouth: 'tight'},
  embarrassed: {brow: 0.5, browTilt: 0.9, lid: 0.25, gaze: [-0.6, 0.5], mouth: 'cringe', blush: 1},
  sad: {brow: 0.3, browTilt: 1, lid: 0.35, gaze: [0, 0.6], mouth: 'frown'},
  surprised: {brow: 1, browTilt: 0.2, lid: 0, gaze: [0, 0], mouth: 'o'},
  thinking: {brow: 0.1, browTilt: 0, browAsym: 0.8, lid: 0.15, gaze: [0.6, -0.7], mouth: 'side'},
  annoyed: {brow: -0.6, browTilt: -1, lid: 0.35, gaze: [0, 0], mouth: 'frown'},
  talk: {brow: 0.2, browTilt: 0.1, lid: 0.08, gaze: [0, 0], mouth: 'talk', open: 0.5},
};
export const mixFace = (a: Face, b: Face, k: number): Face => {
  const L = (x: number, y: number) => x + (y - x) * k;
  return {brow: L(a.brow, b.brow), browTilt: L(a.browTilt, b.browTilt), browAsym: L(a.browAsym ?? 0, b.browAsym ?? 0),
    lid: L(a.lid, b.lid), lower: L(a.lower ?? 0, b.lower ?? 0), gaze: [L(a.gaze[0], b.gaze[0]), L(a.gaze[1], b.gaze[1])],
    mouth: k < 0.5 ? a.mouth : b.mouth, open: L(a.open ?? 0, b.open ?? 0), blush: L(a.blush ?? 0, b.blush ?? 0)};
};

/** Limb angles in degrees. Mirrored per side so both sides read the same:
 *  a: upper limb, 0 = straight down, + = away from the body (outward), 90 = horizontal outward, 180 = straight up
 *  b: bend at the elbow/knee, + = the forearm/shin folds back toward the body's centre line
 *  abs: angles are absolute screen angles (+ = toward screen-right): used for walking, where both legs swing the same way */
export type Limb = {a: number; b: number; abs?: boolean};
export type Pose = {
  lean: number; tilt: number; turn: number; nod: number; bodyTurn: number;
  armL: Limb; armR: Limb; handL: HandKind; handR: HandKind; handLrot?: number; handRrot?: number;
  legL: Limb; legR: Limb; thigh?: number;              // thigh foreshortening (1 standing … ≈0.35 sitting, facing camera)
  y?: number;                                          // body offset (bob)
  back?: boolean;                                      // seen from behind
};
export const POSES: Record<string, Pose> = {
  stand: {lean: 0, tilt: 0, turn: 0.25, nod: 0, bodyTurn: 0.25, armL: {a: 9, b: 8}, armR: {a: 9, b: 8}, handL: 'relaxed', handR: 'relaxed',
    legL: {a: 4, b: 0}, legR: {a: 4, b: 0}},
  wave: {lean: -2, tilt: 5, turn: 0.3, nod: 0, bodyTurn: 0.25, armL: {a: 9, b: 8}, armR: {a: 135, b: -40}, handL: 'relaxed', handR: 'wave',
    legL: {a: 4, b: 0}, legR: {a: 5, b: 0}},
  think: {lean: 0, tilt: -6, turn: 0.4, nod: 2, bodyTurn: 0.3, armL: {a: -18, b: 72}, armR: {a: -14, b: 152}, handL: 'fist', handR: 'chin',
    legL: {a: 4, b: 0}, legR: {a: 4, b: 0}},
  phone: {lean: 2, tilt: 10, turn: 0.3, nod: 6, bodyTurn: 0.2, armL: {a: 9, b: 10}, armR: {a: -8, b: 128}, handL: 'relaxed', handR: 'phone',
    legL: {a: 4, b: 0}, legR: {a: 4, b: 0}},
  facepalm: {lean: 4, tilt: 10, turn: 0.15, nod: 8, bodyTurn: 0.1, armL: {a: 9, b: 8}, armR: {a: 108, b: 232}, handL: 'relaxed', handR: 'open', handRrot: 0,
    legL: {a: 4, b: 0}, legR: {a: 4, b: 0}},
  shrug: {lean: 0, tilt: -6, turn: 0.15, nod: -2, bodyTurn: 0.1, armL: {a: 32, b: -72}, armR: {a: 32, b: -72}, handL: 'open', handR: 'open', handLrot: 180, handRrot: 180,
    legL: {a: 4, b: 0}, legR: {a: 4, b: 0}},
  point: {lean: 0, tilt: 3, turn: 0.45, nod: 0, bodyTurn: 0.35, armL: {a: 9, b: 8}, armR: {a: 78, b: -6}, handL: 'relaxed', handR: 'point',
    legL: {a: 4, b: 0}, legR: {a: 4, b: 0}},
  explain: {lean: 0, tilt: 4, turn: 0.35, nod: 0, bodyTurn: 0.25, armL: {a: 22, b: 62}, armR: {a: 26, b: 70}, handL: 'open', handR: 'open', handLrot: 60, handRrot: -60,
    legL: {a: 4, b: 0}, legR: {a: 4, b: 0}},
  sit: {lean: -2, tilt: 0, turn: 0.3, nod: 0, bodyTurn: 0.25, armL: {a: 12, b: 42}, armR: {a: 12, b: 42}, handL: 'relaxed', handR: 'relaxed',
    legL: {a: 8, b: -10}, legR: {a: 8, b: -10}, thigh: 0.32},
};
export const mixPose = (a: Pose, b: Pose, k: number): Pose => {
  const L = (x: number, y: number) => x + (y - x) * k;
  const LL = (x: Limb, y: Limb) => ({a: L(x.a, y.a), b: L(x.b, y.b), abs: k < 0.5 ? x.abs : y.abs});
  return {lean: L(a.lean, b.lean), tilt: L(a.tilt, b.tilt), turn: L(a.turn, b.turn), nod: L(a.nod, b.nod), bodyTurn: L(a.bodyTurn, b.bodyTurn),
    armL: LL(a.armL, b.armL), armR: LL(a.armR, b.armR), handL: k < 0.5 ? a.handL : b.handL, handR: k < 0.5 ? a.handR : b.handR,
    handLrot: L(a.handLrot ?? 0, b.handLrot ?? 0), handRrot: L(a.handRrot ?? 0, b.handRrot ?? 0),
    legL: LL(a.legL, b.legL), legR: LL(a.legR, b.legR), thigh: L(a.thigh ?? 1, b.thigh ?? 1), y: L(a.y ?? 0, b.y ?? 0)};
};

/** A walking pose at phase p (0…1 per step pair), built on top of a base pose. */
export const walkPose = (base: Pose, p: number, dir = 1): Pose => {
  const s = Math.sin(p * 2 * Math.PI), c = Math.cos(p * 2 * Math.PI);
  return {...base, armL: {a: -20 * s * dir - 4, b: 14 * dir, abs: true}, armR: {a: 20 * s * dir + 4, b: 14 * dir, abs: true},
    legL: {a: 24 * s * dir, b: -Math.max(0, -c) * 40 * dir, abs: true}, legR: {a: -24 * s * dir, b: -Math.max(0, c) * 40 * dir, abs: true},
    y: -Math.abs(Math.cos(p * 2 * Math.PI)) * 7 + 4, lean: base.lean + 3 * dir};
};

const rad = (d: number) => (d * Math.PI) / 180;
const dirv = (deg: number): [number, number] => [Math.sin(rad(deg)), Math.cos(rad(deg))];
const add = (p: [number, number], d: [number, number], l: number): [number, number] => [p[0] + d[0] * l, p[1] + d[1] * l];
const rot = (p: [number, number], deg: number): [number, number] => {
  const c = Math.cos(rad(deg)), s = Math.sin(rad(deg));
  return [p[0] * c - p[1] * s, p[0] * s + p[1] * c];
};

/** an outlined limb: ink stroke underneath, colour on top (round joins = seamless joints) */
const Seg: React.FC<{pts: [number, number][]; w: number; fill: string; lw?: number; shade?: string; cap?: 'round' | 'butt'}> = ({pts, w, fill, lw = LW, shade, cap = 'round'}) => {
  const d = 'M ' + pts.map(p => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(' L ');
  if (cap === 'butt') return (<g><path d={d} stroke={INK} strokeWidth={w + lw * 2} fill="none" strokeLinecap="butt" />
    <path d={d} stroke={fill} strokeWidth={w} fill="none" strokeLinecap="butt" transform={`translate(0,0)`} /></g>);
  return (<g><path d={d} stroke={INK} strokeWidth={w + lw * 2} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    <path d={d} stroke={shade ?? fill} strokeWidth={w} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    {shade && <path d={d} stroke={fill} strokeWidth={w * 0.6} fill="none" strokeLinecap="round" strokeLinejoin="round"
                    transform={`translate(${-w * 0.17},${-w * 0.04})`} />}</g>);
};

/* ── hands: a small library drawn pointing down from the wrist (0,0), then rotated along the forearm.
 *  Fingers are outlined capsules merged into the palm: ink pass first, colour pass second (no seams). ── */
export type HandShape = HandKind | 'thumbsup';
type Cap = [number, number, number, number, number];   // x1,y1,x2,y2,width
const HANDS: Record<string, {palm: string; caps: Cap[]; lines?: string; extra?: (skin: string) => React.ReactNode}> = {
  relaxed: {palm: 'M -12,0 C -15,10 -15,22 -12,30 C -9,40 -4,46 2,47 C 8,47 11,42 12,34 C 13,24 13,12 10,0 Z',
    caps: [[-11, 8, -21, 24, 8.5]], lines: 'M -3,31 C -2,38 -1,43 0,46 M 4,30 C 5,36 6,41 6,44'},
  open: {palm: 'M -13,0 C -15,9 -15,19 -12,28 L 13,28 C 15,19 15,9 13,0 Z',
    caps: [[-9, 26, -12, 50, 7.6], [-2, 27, -2, 55, 7.8], [5, 27, 7, 52, 7.6], [11, 25, 15, 44, 7], [-12, 10, -25, 27, 8.6]]},
  wave: {palm: 'M -13,0 C -15,9 -15,19 -12,28 L 13,28 C 15,19 15,9 13,0 Z',
    caps: [[-9, 26, -16, 49, 7.6], [-2, 27, -4, 55, 7.8], [5, 27, 9, 52, 7.6], [11, 25, 19, 43, 7], [-12, 10, -27, 22, 8.6]]},
  point: {palm: 'M -13,0 C -16,10 -16,24 -10,32 C -4,38 8,37 12,30 C 15,22 14,8 11,0 Z',
    caps: [[5, 28, 7, 58, 7.6], [-12, 10, -20, 24, 8.4]], lines: 'M -10,26 C -4,30 2,30 6,27 M -8,32 C -4,34 0,34 3,33'},
  fist: {palm: 'M -13,0 C -17,10 -17,24 -11,32 C -5,38 8,37 12,30 C 15,22 14,8 11,0 Z',
    caps: [[-12, 12, -6, 26, 8.6]], lines: 'M -9,24 C -3,28 4,28 10,24 M -6,31 C -2,33 3,33 7,31'},
  hold: {palm: 'M -13,0 C -17,10 -17,24 -11,32 C -5,38 8,37 12,30 C 15,22 14,8 11,0 Z',
    caps: [[-13, 12, -16, 26, 8.6]], lines: 'M -9,22 C -3,26 4,26 10,22 M -7,29 C -2,32 3,32 8,29'},
  chin: {palm: 'M -13,0 C -17,10 -17,24 -11,32 C -5,38 8,37 12,30 C 15,22 14,8 11,0 Z',
    caps: [[-12, 14, -8, 28, 8.4]], lines: 'M -9,24 C -3,28 4,28 10,24'},
  thumbsup: {palm: 'M -13,0 C -17,10 -17,24 -11,32 C -5,38 8,37 12,30 C 15,22 14,8 11,0 Z',
    caps: [[-12, 18, -30, 14, 8.6]], lines: 'M -9,24 C -3,28 4,28 10,24 M -6,31 C -2,33 3,33 7,31'},
  phone: {palm: 'M -12,0 C -15,8 -15,18 -12,26 L 12,26 C 14,18 14,8 12,0 Z',
    caps: [[10, 20, 14, 40, 7], [-12, 12, -10, 34, 8.4]],
    extra: () => <g><rect x={-16} y={18} width={32} height={56} rx={6} fill="#23262F" stroke={INK} strokeWidth={3} />
      <rect x={-12} y={23} width={24} height={44} rx={3} fill="#9FC4E8" /></g>},
};
export const Hand: React.FC<{kind: HandShape; skin: string; shade: string; flip?: boolean}> = ({kind, skin, shade, flip}) => {
  const h = HANDS[kind] ?? HANDS.relaxed;
  const line = (c: Cap, w: number, col: string, k: number) =>
    <path key={k} d={`M ${c[0]},${c[1]} L ${c[2]},${c[3]}`} stroke={col} strokeWidth={w} strokeLinecap="round" fill="none" />;
  const before = kind === 'phone' ? h.caps.slice(0, 1) : [];
  const after = kind === 'phone' ? h.caps.slice(1) : h.caps;
  return (
    <g transform={flip ? 'scale(-1,1)' : undefined}>
      {before.map((c, i) => line(c, c[4] + 6.4, INK, i))}{before.map((c, i) => line(c, c[4], skin, 10 + i))}
      {after.map((c, i) => line(c, c[4] + 6.4, INK, 20 + i))}
      <path d={h.palm} fill={skin} stroke={INK} strokeWidth={3.2} strokeLinejoin="round" />
      <path d={h.palm} fill={shade} opacity={0.35} transform="translate(4,2) scale(0.7)" />
      {h.extra?.(skin)}
      {after.map((c, i) => line(c, c[4], skin, 30 + i))}
      {h.lines && <path d={h.lines} stroke={INK} strokeWidth={2} fill="none" strokeLinecap="round" />}
    </g>
  );
};

/* ── the character definition: shapes, colours and proportions ── */
export type Design = {
  id: string;
  skin: string; skinShade: string; lips: string; hair: string; hairShade: string; brows: string; iris: string;
  top: string; topShade: string; inner: string; pants: string; pantsShade: string; shoes: string; sleeve: 'long' | 'rolled';
  shoulderW: number; hipW: number; torsoL: number; armW: number; legW: number; headW: number; headH: number;
  jaw: 'oval' | 'square';
  hairBack: (turn: number) => React.ReactNode; hairFront: (turn: number) => React.ReactNode;
  beard?: (turn: number) => React.ReactNode; extras?: (turn: number) => React.ReactNode; torsoDetail?: (turn: number) => React.ReactNode;
  lashes?: boolean; earring?: boolean; backHair?: () => React.ReactNode;
};

/* ── head ── */
export const HeadV2: React.FC<{d: Design; face: Face; turn: number; blink: number; back?: boolean}> = ({d, face, turn, blink, back}) => {
  const W = d.headW, H = d.headH;
  const fx = turn * 15;
  const head = d.jaw === 'oval'
    ? `M 0,${-H / 2} C ${W * 0.55},${-H / 2} ${W / 2 + 2},${-H * 0.05} ${W * 0.46},${H * 0.12} C ${W * 0.4},${H * 0.34} ${W * 0.2},${H / 2} ${turn * 6},${H / 2} C ${-W * 0.2},${H / 2} ${-W * 0.4},${H * 0.34} ${-W * 0.46},${H * 0.12} C ${-W / 2 - 2},${-H * 0.05} ${-W * 0.55},${-H / 2} 0,${-H / 2} Z`
    : `M 0,${-H / 2} C ${W * 0.56},${-H / 2} ${W / 2 + 3},${-H * 0.1} ${W / 2},${H * 0.12} C ${W / 2},${H * 0.3} ${W * 0.38},${H * 0.46} ${turn * 6 + W * 0.12},${H / 2} L ${turn * 6 - W * 0.12},${H / 2} C ${-W * 0.38},${H * 0.46} ${-W / 2},${H * 0.3} ${-W / 2},${H * 0.12} C ${-W / 2 - 3},${-H * 0.1} ${-W * 0.56},${-H / 2} 0,${-H / 2} Z`;
  const sp = 21 * (1 - 0.22 * Math.abs(turn));
  const eyes: [number, number, number][] = [[fx - sp, 1 - Math.max(0, turn) * 0.3, -1], [fx + sp, 1 - Math.max(0, -turn) * 0.3, 1]];
  const lidC = Math.min(1, 0.16 + face.lid * 0.84 + blink * (1 - face.lid));
  const ey = -4;
  const ears = Math.abs(turn) < 0.2 ? [-1, 1] : [turn > 0 ? -1 : 1];
  if (back) return (
    <g>
      {[-1, 1].map(s => <ellipse key={s} cx={s * (W / 2 - 2)} cy={4} rx={9} ry={13} fill={d.skin} stroke={INK} strokeWidth={LWi + 0.6} />)}
      <path d={head} fill={d.skin} stroke={INK} strokeWidth={LW} strokeLinejoin="round" />
      {d.backHair?.()}
    </g>
  );
  const hc = `${d.id}-hc-${Math.round(turn * 100)}`;
  return (
    <g>
      {d.hairBack(turn)}
      {ears.map(s => <g key={s}>
        <ellipse cx={s * (W / 2 - 2) - turn * 10} cy={4} rx={9} ry={13} fill={d.skin} stroke={INK} strokeWidth={LWi + 0.6} />
        <path d={`M ${s * (W / 2 - 4) - turn * 10},${-2} q ${s * 4},6 0,12`} stroke={d.skinShade} strokeWidth={2.4} fill="none" />
        {d.earring && <circle cx={s * (W / 2 - 3) - turn * 10} cy={20} r={3.4} fill="#D9A441" stroke={INK} strokeWidth={1.6} />}
      </g>)}
      <path d={head} fill={d.skin} stroke={INK} strokeWidth={LW} strokeLinejoin="round" />
      <clipPath id={hc}><path d={head} /></clipPath>
      <g clipPath={`url(#${hc})`}>
        <ellipse cx={W * 0.62 + turn * 12} cy={H * 0.08} rx={W * 0.34} ry={H * 0.7} fill={d.skinShade} opacity={0.42} />
        <ellipse cx={fx - 26} cy={14} rx={10} ry={6} fill="#E08A6E" opacity={0.16} />
        <ellipse cx={fx + 26} cy={14} rx={10} ry={6} fill="#E08A6E" opacity={0.12} />
      </g>
      <path d={`M ${-W * 0.42},${H * 0.18} C ${-W * 0.3},${H * 0.42} ${W * 0.1},${H * 0.5} ${W * 0.36},${H * 0.3}`} stroke={d.skinShade}
            strokeWidth={6} fill="none" opacity={0.35} strokeLinecap="round" />
      {d.beard?.(turn)}
      {/* eyes */}
      {eyes.map(([x, sx, side], i) => {
        const w = 12 * sx, h = 9.2;
        const top = ey - h + lidC * h * 2;
        const lower = (face.lower ?? 0) * h * 0.6;
        const id = `${d.id}-eye${i}-${Math.round(turn * 100)}`;
        if (lidC > 0.9) return <path key={i} d={`M ${x - w},${ey} Q ${x},${ey + 6} ${x + w},${ey}`} stroke={INK} strokeWidth={3.4} fill="none" strokeLinecap="round" />;
        return (
          <g key={i}>
            <clipPath id={id}><path d={eyeShape(x, ey, w, h, side)} /></clipPath>
            <path d={eyeShape(x, ey, w, h, side)} fill="#FBF6EC" />
            <g clipPath={`url(#${id})`}>
              <circle cx={x + face.gaze[0] * w * 0.45 + turn * 2.5} cy={ey + 1 + face.gaze[1] * h * 0.4} r={7.2 * Math.min(1, sx + 0.15)} fill={d.iris} />
              <circle cx={x + face.gaze[0] * w * 0.45 + turn * 2.5} cy={ey + 2 + face.gaze[1] * h * 0.4} r={3.4} fill="#160C08" />
              <circle cx={x + face.gaze[0] * w * 0.45 + turn * 2.5 - 2.2} cy={ey - 0.5 + face.gaze[1] * h * 0.4} r={1.9} fill="#FFFFFF" />
              <rect x={x - w - 2} y={ey - h - 2} width={w * 2 + 4} height={Math.max(0, top - (ey - h) + 2)} fill={d.skin} />
              <rect x={x - w - 2} y={ey + h - lower} width={w * 2 + 4} height={h} fill={d.skin} />
            </g>
            <path d={eyeShape(x, ey, w, h, side)} fill="none" stroke={INK} strokeWidth={2.2} strokeLinejoin="round" />
            <path d={`M ${x - w - 1},${Math.max(top, ey - h * 0.6) + 2} Q ${x},${top - 2} ${x + w + 1},${Math.max(top, ey - h * 0.7) + 1}`} stroke={INK} strokeWidth={3.6} fill="none" strokeLinecap="round" />
            {d.lashes && <path d={`M ${x + side * w * 0.85},${ey - h * 0.55 + lidC * h} l ${side * 5},-4`} stroke={INK} strokeWidth={2.6} strokeLinecap="round" />}
          </g>
        );
      })}
      {/* brows */}
      {eyes.map(([x, sx, side], i) => {
        const inner = -side;                                       // inner end points toward the face centre
        const base = ey - 21 - face.brow * 6 - (i === 1 ? (face.browAsym ?? 0) * 7 : 0);
        const tilt = face.browTilt * 5;
        const x1 = x - 12 * sx, x2 = x + 12 * sx;
        const y1 = base + (inner < 0 ? -tilt : tilt * 0.4), y2 = base + (inner > 0 ? -tilt : tilt * 0.4);
        return <path key={`b${i}`} d={`M ${x1},${y1} Q ${x},${Math.min(y1, y2) - 4} ${x2},${y2}`} stroke={d.brows} strokeWidth={5.4}
                     fill="none" strokeLinecap="round" />;
      })}
      {/* nose: side line toward the turn, nostril base, soft shadow */}
      <ellipse cx={fx + turn * 9 + 2} cy={22} rx={8} ry={3.2} fill={d.skinShade} opacity={0.45} />
      <path d={`M ${fx + turn * 11 + 4},${-2} Q ${fx + turn * 13 + 9},${10} ${fx + turn * 10 + 6},${18}`} stroke={INK} strokeWidth={2.4} fill="none" strokeLinecap="round" />
      <path d={`M ${fx + turn * 9 - 6},${17.5} q 3,3.5 7,1.5 q 3,2 6,-0.5`} stroke={INK} strokeWidth={2.4} fill="none" strokeLinecap="round" />
      {/* eyelid creases */}
      {eyes.map(([x, sx], i) => <path key={`c${i}`} d={`M ${x - 9 * sx},${ey - 15} Q ${x},${ey - 19} ${x + 9 * sx},${ey - 15}`} stroke={d.skinShade}
                                    strokeWidth={2} fill="none" opacity={0.8} strokeLinecap="round" />)}
      {/* blush */}
      {(face.blush ?? 0) > 0 && [-1, 1].map(s => <ellipse key={s} cx={fx + s * 26} cy={16} rx={9} ry={5} fill="#D9705A" opacity={0.45 * (face.blush ?? 0)} />)}
      <Mouth x={fx + turn * 6} y={33} face={face} d={d} />
      {d.hairFront(turn)}
      {d.extras?.(turn)}
    </g>
  );
};

/** almond eye: rounder at the inner corner, tapered at the outer corner (side = −1 left eye, 1 right eye) */
const eyeShape = (x: number, y: number, w: number, h: number, side: number) => {
  const o = side * w, i = -side * w;
  return `M ${x + i},${y + 1} C ${x + i * 0.9},${y - h} ${x + o * 0.5},${y - h * 1.1} ${x + o},${y - h * 0.25} C ${x + o * 0.6},${y + h * 0.95} ${x + i * 0.6},${y + h} ${x + i},${y + 1} Z`;
};

const Mouth: React.FC<{x: number; y: number; face: Face; d: Design}> = ({x, y, face, d}) => (
  <g>
    {['neutral', 'smile', 'tight', 'side', 'frown'].includes(face.mouth) &&
      <path d={`M ${x - 7},${y + 4} Q ${x},${y + 10} ${x + 7},${y + 4} Q ${x},${y + 6} ${x - 7},${y + 4} Z`} fill={d.lips} opacity={0.55} />}
    <MouthLine x={x} y={y} face={face} d={d} />
  </g>
);
const MouthLine: React.FC<{x: number; y: number; face: Face; d: Design}> = ({x, y, face, d}) => {
  const st = {stroke: INK, strokeWidth: 3.2, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const};
  switch (face.mouth) {
    case 'smile': return <path {...st} fill="none" d={`M ${x - 13},${y - 3} Q ${x},${y + 9} ${x + 13},${y - 3}`} />;
    case 'grin': case 'laugh': {
      const h = face.mouth === 'laugh' ? 17 : 11;
      return <g>
        <path {...st} fill="#5A1E1A" d={`M ${x - 15},${y - 4} Q ${x},${y - 1} ${x + 15},${y - 4} Q ${x + 12},${y + h} ${x},${y + h + 1} Q ${x - 12},${y + h} ${x - 15},${y - 4} Z`} />
        <path fill="#FBF6EC" d={`M ${x - 12},${y - 2} Q ${x},${y + 1} ${x + 12},${y - 2} L ${x + 11},${y + 3} Q ${x},${y + 5} ${x - 11},${y + 3} Z`} />
        {face.mouth === 'laugh' && <ellipse cx={x + 1} cy={y + h - 3} rx={6} ry={3.5} fill="#C9615A" />}
      </g>;
    }
    case 'frown': return <path {...st} fill="none" d={`M ${x - 11},${y + 4} Q ${x},${y - 4} ${x + 11},${y + 4}`} />;
    case 'o': return <ellipse cx={x} cy={y + 2} rx={6} ry={8} fill="#5A1E1A" stroke={INK} strokeWidth={3} />;
    case 'cringe': return <g>
      <path {...st} fill="#FBF6EC" d={`M ${x - 15},${y + 2} Q ${x},${y - 4} ${x + 15},${y + 3} L ${x + 13},${y + 9} Q ${x},${y + 6} ${x - 13},${y + 9} Z`} />
      <path d={`M ${x - 5},${y - 1} L ${x - 5},${y + 8} M ${x + 5},${y - 1} L ${x + 5},${y + 8}`} stroke={INK} strokeWidth={1.6} />
    </g>;
    case 'talk': {
      const o = face.open ?? 0.4;
      return <path {...st} fill="#5A1E1A" d={`M ${x - 11},${y - 1} Q ${x},${y + 1} ${x + 11},${y - 1} Q ${x + 8},${y + 3 + o * 14} ${x},${y + 4 + o * 14} Q ${x - 8},${y + 3 + o * 14} ${x - 11},${y - 1} Z`} />;
    }
    case 'side': return <path {...st} fill="none" d={`M ${x - 9},${y + 1} Q ${x + 2},${y + 3} ${x + 11},${y - 3}`} />;
    case 'tight': return <path {...st} fill="none" d={`M ${x - 10},${y + 2} Q ${x},${y} ${x + 10},${y + 2}`} />;
    default: return <path {...st} fill="none" d={`M ${x - 10},${y} Q ${x},${y + 4} ${x + 10},${y}`} />;
  }
};

/* ── the full character ── */
export const Toon: React.FC<{d: Design; pose: Pose; face: Face; blink?: number; breathe?: number; holding?: React.ReactNode}> =
  ({d, pose, face, blink = 0, breathe = 0}) => {
    const lean = pose.lean;
    const tl = d.torsoL, sw = d.shoulderW * (1 - 0.12 * Math.abs(pose.bodyTurn)), hw = d.hipW * (1 - 0.1 * Math.abs(pose.bodyTurn));
    const bt = pose.bodyTurn * 10;
    const P = (x: number, y: number) => rot([x, y], lean);
    const shL = P(-sw / 2 + bt, -tl + breathe), shR = P(sw / 2 + bt, -tl + breathe);
    const neck = P(bt * 1.3, -tl - 6 + breathe);
    const hipL = P(-hw / 2 + 6, -6), hipR = P(hw / 2 - 6, -6);
    const ua = 86, fa = 80, th = 100 * (pose.thigh ?? 1), sh = 98;
    const ang = (l: Limb, side: number) => l.abs ? [l.a, l.a + l.b] : [side * l.a, side * (l.a - l.b)];
    const arm = (s: [number, number], l: Limb, side: number): [number, number][] => {
      const [u, f] = ang(l, side);
      const e = add(s, dirv(u + lean), ua);
      return [s, e, add(e, dirv(f + lean), fa)];
    };
    const leg = (h: [number, number], l: Limb, side: number): [number, number][] => {
      const [u, f] = ang(l, side);
      const k = add(h, dirv(u), th);
      return [h, k, add(k, dirv(f), sh)];
    };
    const aL = arm(shL, pose.armL, -1), aR = arm(shR, pose.armR, 1), lL = leg(hipL, pose.legL, -1), lR = leg(hipR, pose.legR, 1);
    const handAt = (pts: [number, number][], kind: HandKind, extra = 0, flip = false) => {
      const [e, w] = [pts[1], pts[2]];
      const ang = (Math.atan2(w[0] - e[0], w[1] - e[1]) * 180) / Math.PI;
      return <g transform={`translate(${w[0]},${w[1]}) rotate(${-ang + extra})`}><Hand kind={kind} skin={d.skin} shade={d.skinShade} flip={flip} /></g>;
    };
    const sleeve = (pts: [number, number][]) => d.sleeve === 'rolled'
      ? <g><Seg pts={[pts[0], pts[1]]} w={d.armW} fill={d.top} shade={d.topShade} />
          <Seg pts={[pts[1], pts[2]]} w={d.armW - 7} fill={d.skin} shade={d.skinShade} />
          <Seg pts={[add(pts[1], [(pts[2][0] - pts[1][0]) / fa, (pts[2][1] - pts[1][1]) / fa], -4), add(pts[1], [(pts[2][0] - pts[1][0]) / fa, (pts[2][1] - pts[1][1]) / fa], 12)]} w={d.armW + 3} fill={d.topShade} lw={LWi} cap="butt" /></g>
      : <g><Seg pts={pts} w={d.armW} fill={d.top} shade={d.topShade} />
          <Seg pts={[add(pts[2], [(pts[1][0] - pts[2][0]) / fa, (pts[1][1] - pts[2][1]) / fa], 10), pts[2]]} w={d.armW - 1} fill={d.topShade} lw={LWi} /></g>;
    const shoe = (pts: [number, number][], s: number) => {
      const a = pts[2];
      const sideways = Math.abs(pose.bodyTurn) > 0.2 ? Math.sign(pose.bodyTurn) : 0;
      return <path d={sideways
        ? `M ${a[0] - 14},${a[1] - 6} C ${a[0] - 14},${a[1] + 10} ${a[0] + sideways * 34},${a[1] + 12} ${a[0] + sideways * 36},${a[1] + 2} C ${a[0] + sideways * 30},${a[1] - 8} ${a[0] + 4},${a[1] - 10} ${a[0] - 14},${a[1] - 6} Z`
        : `M ${a[0] - 19},${a[1] - 4} C ${a[0] - 24},${a[1] + 16} ${a[0] + 24},${a[1] + 16} ${a[0] + 19},${a[1] - 4} C ${a[0] + 12},${a[1] - 12} ${a[0] - 12},${a[1] - 12} ${a[0] - 19},${a[1] - 4} Z`}
        fill={d.shoes} stroke={INK} strokeWidth={LWi + 0.8} strokeLinejoin="round" />;
    };
    const mid = (p: [number, number], q: [number, number], k: number): [number, number] => [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k];
    const wL = mid(shL, hipL, 0.62), wR = mid(shR, hipR, 0.62);
    const torso = `M ${neck[0] - 18},${neck[1] + 2} C ${shL[0] + 18},${shL[1] - 8} ${shL[0] - 6},${shL[1] - 4} ${shL[0] - d.armW * 0.45},${shL[1] + 14}
      C ${shL[0] - d.armW * 0.5},${shL[1] + 50} ${wL[0] + 4},${wL[1] - 20} ${wL[0] + 6},${wL[1]}
      C ${wL[0] + 4},${wL[1] + 22} ${hipL[0] - 12},${hipL[1] - 14} ${hipL[0] - 10},${hipL[1] + 10} L ${hipR[0] + 10},${hipR[1] + 10}
      C ${hipR[0] + 12},${hipR[1] - 14} ${wR[0] - 4},${wR[1] + 22} ${wR[0] - 6},${wR[1]}
      C ${wR[0] - 4},${wR[1] - 20} ${shR[0] + d.armW * 0.5},${shR[1] + 50} ${shR[0] + d.armW * 0.45},${shR[1] + 14}
      C ${shR[0] + 6},${shR[1] - 4} ${shR[0] - 18},${shR[1] - 8} ${neck[0] + 18},${neck[1] + 2} Z`;
    const head = add(neck, dirv(180 + lean + pose.tilt * 0.3), d.headH * 0.5 + 20);
    // draw order: the arm on the far side of a turned body goes behind the torso
    const farArm = pose.bodyTurn > 0.15 ? 'L' : pose.bodyTurn < -0.15 ? 'R' : null;
    const armEl = (side: 'L' | 'R') => side === 'L'
      ? <g key="L">{sleeve(aL)}{handAt(aL, pose.handL, pose.handLrot ?? 0, true)}</g>
      : <g key="R">{sleeve(aR)}{handAt(aR, pose.handR, pose.handRrot ?? 0)}</g>;
    return (
      <g transform={`translate(0,${pose.y ?? 0})`}>
        {farArm && armEl(farArm)}
        <Seg pts={lL} w={d.legW} fill={d.pants} shade={d.pantsShade} />
        <Seg pts={lR} w={d.legW} fill={d.pants} shade={d.pantsShade} />
        {shoe(lL, -1)}{shoe(lR, 1)}
        <Seg pts={[[neck[0], neck[1] + 14], [neck[0], neck[1] - 26]]} w={26} fill={d.skin} shade={d.skinShade} />
        <path d={torso} fill={d.top} stroke={INK} strokeWidth={LW} strokeLinejoin="round" />
        <clipPath id={`${d.id}-tc-${Math.round(pose.bodyTurn * 100)}-${Math.round(lean)}`}><path d={torso} /></clipPath>
        <g clipPath={`url(#${d.id}-tc-${Math.round(pose.bodyTurn * 100)}-${Math.round(lean)})`}>
          <path d={`M ${wR[0] - 18},${shR[1] - 30} L ${shR[0] + 80},${shR[1] - 30} L ${hipR[0] + 80},${hipR[1] + 30} L ${hipR[0] - 24},${hipR[1] + 30} C ${wR[0] - 30},${wR[1]} ${wR[0] - 26},${wR[1] - 60} ${wR[0] - 18},${shR[1] - 30} Z`}
                fill={d.topShade} opacity={0.75} />
          <path d={`M ${wL[0] + 14},${wL[1] - 6} q 10,10 4,26 M ${wR[0] - 16},${wR[1] - 4} q -8,12 -2,26`} stroke={INK} strokeWidth={2} fill="none" opacity={0.6} />
        </g>
        <path d={torso} fill="none" stroke={INK} strokeWidth={LW} strokeLinejoin="round" />
        <path d={`M ${hipL[0] - 6},${hipL[1] - 2} L ${hipR[0] + 6},${hipR[1] - 2}`} stroke={d.topShade} strokeWidth={8} opacity={0.7} />
        {!pose.back && <g transform={`translate(${neck[0]},${neck[1]}) rotate(${lean})`}>{d.torsoDetail?.(pose.bodyTurn)}</g>}
        {pose.back && <path d={`M ${neck[0]},${neck[1] + 10} L ${(hipL[0] + hipR[0]) / 2},${hipL[1] + 6}`} stroke={INK} strokeWidth={2} opacity={0.5} />}
        <g transform={`translate(${head[0]},${head[1] + pose.nod}) rotate(${pose.tilt + lean})`}>
          <HeadV2 d={d} face={face} turn={pose.turn} blink={blink} back={pose.back} />
        </g>
        {(['L', 'R'] as const).filter(s => s !== farArm).map(armEl)}
      </g>
    );
  };
