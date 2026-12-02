import DefaultTheme from 'vitepress/theme';
import type { Theme } from 'vitepress';
import ModelViewer3D from './components/ModelViewer3D.vue';
import './custom.css';

const theme: Theme = {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('ModelViewer3D', ModelViewer3D);
  }
};

export default theme;
