import React from 'react';
import {Composition, Still, staticFile} from 'remotion';
import {CharacterSheet} from './scenes/CharacterSheet';
import {TheReplay} from './scenes/Replay';
import tl from '../public/the-replay/timeline.json';
import {FONT} from './brand';

const fontCss = `
@font-face { font-family: ${FONT}; src: url(${staticFile('fonts/Inter-Medium.otf')}) format('opentype'); font-weight: 500; }
@font-face { font-family: ${FONT}; src: url(${staticFile('fonts/InterDisplay-SemiBold.otf')}) format('opentype'); font-weight: 600; }
@font-face { font-family: ${FONT}; src: url(${staticFile('fonts/InterDisplay-Light.otf')}) format('opentype'); font-weight: 300; }`;
export const Fonts: React.FC = () => <style>{fontCss}</style>;

export const Root: React.FC = () => (
  <>
    <Composition id="TheReplay" component={() => <><Fonts /><TheReplay /></>} durationInFrames={Math.round(tl.duration * 30)} fps={30} width={1920} height={1080} />
    <Still id="SheetAsha" component={() => <><Fonts /><CharacterSheet who="asha" /></>} width={1920} height={1080} />
    <Still id="SheetKabir" component={() => <><Fonts /><CharacterSheet who="kabir" /></>} width={1920} height={1080} />
  </>
);
