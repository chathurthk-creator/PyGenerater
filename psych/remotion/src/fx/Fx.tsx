import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';

/** Paper texture (static): subtle fibres, multiplied over the frame. */
export const Paper: React.FC<{opacity?: number}> = ({opacity = 0.35}) => (
  <AbsoluteFill style={{mixBlendMode: 'multiply', opacity, pointerEvents: 'none'}}>
    <svg width={1920} height={1080}>
      <filter id="paperf"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={3} seed={4} />
        <feColorMatrix values="0 0 0 0 0.85  0 0 0 0 0.8  0 0 0 0 0.72  0 0 0 0.55 0" /></filter>
      <rect width={1920} height={1080} filter="url(#paperf)" />
    </svg>
  </AbsoluteFill>
);

/** Film grain (animated, every 2 frames). */
export const Grain: React.FC<{opacity?: number}> = ({opacity = 0.07}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{mixBlendMode: 'overlay', opacity, pointerEvents: 'none'}}>
      <svg width={1920} height={1080}>
        <filter id={`g${Math.floor(f / 2)}`}><feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves={2} seed={Math.floor(f / 2)} />
          <feColorMatrix type="saturate" values="0" /></filter>
        <rect width={1920} height={1080} filter={`url(#g${Math.floor(f / 2)})`} />
      </svg>
    </AbsoluteFill>
  );
};

export const Vignette: React.FC<{strength?: number; color?: string}> = ({strength = 0.55, color = '#060B14'}) => (
  <AbsoluteFill style={{pointerEvents: 'none',
    background: `radial-gradient(ellipse 75% 70% at 50% 48%, rgba(0,0,0,0) 55%, ${color}${Math.round(strength * 255).toString(16).padStart(2, '0')} 100%)`}} />
);
