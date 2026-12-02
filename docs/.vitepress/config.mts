import { defineConfig } from 'vitepress';
import { withMermaid } from 'vitepress-plugin-mermaid';

export default withMermaid(
  defineConfig({
    title: '4L Drybox Auto-Rewinder',
    description: 'Shelf-mounted 4L cereal container auto-rewinding filament drybox for Prusa MK3.5S + MMU3.',
    base: process.env.GITHUB_ACTIONS ? '/filament-drybox-rewinder/' : '/',
    cleanUrls: true,

    head: [
      ['meta', { name: 'theme-color', content: '#FF5F05' }]
    ],

    themeConfig: {
      siteTitle: '4L Drybox Rewinder',

      nav: [
        { text: 'Home & 3D Viewer', link: '/' },
        { text: 'Downloads', link: '/downloads' },
        { text: 'BOM & Build Guide', link: '/bom-and-build' },
        { text: 'Architecture & Physics', link: '/architecture' },
        { text: 'Changelog', link: '/changelog' }
      ],

      sidebar: [
        {
          text: 'Design & Downloads',
          items: [
            { text: 'Interactive 3D Showcase', link: '/' },
            { text: 'Download Print & CAD Files', link: '/downloads' },
            { text: 'BOM & Assembly Guide', link: '/bom-and-build' }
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
        message: 'Released under the MIT License. Governed by AgenticEngineeringToolbelt.',
        copyright: 'Copyright © 2026 Steven T. Pelech'
      }
    },

    mermaid: {
      theme: 'default'
    }
  })
);
