import React from 'react';
import {Composition, Still, staticFile} from 'remotion';
import {CharacterSheet} from './scenes/CharacterSheet';
import {TheReplay} from './scenes/Replay';
import tl from '../public/the-replay/timeline.json';
import {FONT} from './brand';
import {DesignSheet, HandSheet, PoseSheet} from './toon/Sheets';
import {BedroomScene, CafeScene, MotionTest} from './toon/Scenes';

const fontCss = `
@font-face { font-family: ${FONT}; src: url(${staticFile('fonts/Inter-Medium.otf')}) format('opentype'); font-weight: 500; }
@font-face { font-family: ${FONT}; src: url(${staticFile('fonts/InterDisplay-SemiBold.otf')}) format('opentype'); font-weight: 600; }
@font-face { font-family: ${FONT}; src: url(${staticFile('fonts/InterDisplay-Light.otf')}) format('opentype'); font-weight: 300; }`;
export const Fonts: React.FC = () => <style>{fontCss}</style>;

export const Root: React.FC = () => (
  <>
    <Composition id="TheReplay" component={() => <><Fonts /><TheReplay /></>} durationInFrames={Math.round(tl.duration * 30)} fps={30} width={1920} height={1080} />
    <Still id="V2Asha" component={() => <><Fonts /><DesignSheet who="asha" /></>} width={1920} height={1080} />
    <Still id="V2Kabir" component={() => <><Fonts /><DesignSheet who="kabir" /></>} width={1920} height={1080} />
    <Still id="V2Hands" component={() => <><Fonts /><HandSheet /></>} width={1920} height={1080} />
    <Composition id="V2Motion" component={MotionTest} durationInFrames={330} fps={30} width={1920} height={1080} />
    <Still id="V2Bedroom" component={() => <BedroomScene />} width={1920} height={1080} />
    <Still id="V2BedroomMood" component={() => <BedroomScene mood={1} />} width={1920} height={1080} />
    <Still id="V2Cafe" component={() => <CafeScene />} width={1920} height={1080} />
    <Still id="V2Poses" component={() => <><Fonts /><PoseSheet /></>} width={1920} height={1080} />
    <Still id="SheetAsha" component={() => <><Fonts /><CharacterSheet who="asha" /></>} width={1920} height={1080} />
    <Still id="SheetKabir" component={() => <><Fonts /><CharacterSheet who="kabir" /></>} width={1920} height={1080} />
  </>
);
