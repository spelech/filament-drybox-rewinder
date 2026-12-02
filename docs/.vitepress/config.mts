import { defineConfig } from 'vitepress';
import { withMermaid } from 'vitepress-plugin-mermaid';

export default withMermaid(
  defineConfig({
    title: '4L Drybox Auto-Rewinder',
    description: 'Shelf-mounted 4L cereal container auto-rewinding filament drybox for Prusa MK3.5S + MMU3.',
    base: process.env.DEPLOY_PAGES === 'true' ? '/filament-drybox-rewinder/' : '/',
    cleanUrls: true,
    srcExclude: ['assembly_assets/**'],

    head: [
      ['meta', { name: 'theme-color', content: '#FF5F05' }]
    ],

    themeConfig: {
      siteTitle: '4L Drybox Rewinder',

      nav: [
        { text: 'Home & 3D Viewer', link: '/' },
        { text: 'Assembly Manual', link: '/assembly' },
        { text: 'DFA Analysis', link: '/dfa' },
        { text: 'Bill of Materials', link: '/bom' },
        { text: 'Downloads', link: '/downloads' },
        { text: 'Physics & Arch', link: '/architecture' }
      ],

      sidebar: [
        {
          text: 'Interactive Showcase',
          items: [
            { text: 'Overview & 3D Viewer', link: '/' },
            { text: 'Print & CAD Downloads', link: '/downloads' }
          ]
        },
        {
          text: 'Build & DFA Verification',
          items: [
            { text: 'Illustrated Assembly Manual', link: '/assembly' },
            { text: 'Design for Assembly (DFA)', link: '/dfa' },
            { text: 'Bill of Materials', link: '/bom' }
          ]
        },
        {
          text: 'Engineering Reference',
          items: [
            { text: 'Architecture & Physics Sim', link: '/architecture' },
            { text: 'Changelog (SemVer)', link: '/changelog' }
          ]
        }
      ],

      socialLinks: [
        { icon: 'github', link: 'https://github.com/spelech/filament-drybox-rewinder' }
      ],

      search: {
        provider: 'local'
      },

      footer: {
        message: 'Released under the MIT License · DFA-Verified Parametric CAD · Governed by AgenticEngineeringToolbelt',
        copyright: 'Copyright © 2026 Steven T. Pelech'
      }
    },

    mermaid: {
      theme: 'default'
    }
  })
);
