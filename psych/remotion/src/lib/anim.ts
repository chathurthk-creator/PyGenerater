import {interpolate, Easing} from 'remotion';

export const ease = Easing.bezier(0.45, 0, 0.25, 1);
/** 0→1 between two times (seconds), eased; clamped. */
export const ramp = (t: number, a: number, b: number, e = ease) =>
  interpolate(t, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

/** deterministic pseudo-random in [0,1) */
export const rnd = (n: number) => {
  const x = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};

/** Natural blinking: returns lid closure 0..1 at time t (s). Blinks every 2.6–5 s, 0.16 s long, per seed. */
export const blink = (t: number, seed = 1) => {
  let at = 0.8 + rnd(seed) * 1.5;
  let i = 0;
  while (at < t + 1) {
    const d = t - at;
    if (d >= 0 && d < 0.17) return Math.sin((d / 0.17) * Math.PI);
    at += 2.6 + rnd(seed * 13 + i++) * 2.4;
  }
  return 0;
};

/** Breathing 0..1 (about 15 breaths a minute when calm). */
export const breath = (t: number, rate = 0.25, phase = 0) => 0.5 - 0.5 * Math.cos(2 * Math.PI * rate * t + phase);

/** Small idle head movement (degrees / px). */
export const idle = (t: number, seed = 1) => ({
  rot: Math.sin(t * 0.7 + seed) * 0.8 + Math.sin(t * 0.31 + seed * 2) * 0.6,
  dx: Math.sin(t * 0.45 + seed) * 1.2,
  dy: Math.sin(t * 0.6 + seed * 3) * 0.8,
});

/** Talking mouth openness 0..1 from a simple syllable rhythm (used when no lip-sync audio exists). */
export const talk = (t: number, a: number, b: number, seed = 1) => {
  if (t < a || t > b) return 0;
  const k = Math.min(1, (t - a) / 0.08, (b - t) / 0.08);
  const v = 0.5 + 0.5 * Math.sin(t * 2 * Math.PI * 4.6 + seed) * Math.sin(t * 2 * Math.PI * 1.3 + seed * 2);
  return Math.max(0, v) * k;
};
