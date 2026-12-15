// ESLint configuration of the add-ons in packages/, which the frontend app lints.
//
// The Volto core checkout and the frontend workspace live in frontend/, so the
// paths and the modules are resolved from there. The TypeScript overrides of
// the Volto configuration only match files below its own folder, so they are
// repeated for packages/ here.
const path = require('path');
const { AddonRegistry } = require(
  require.resolve('@plone/registry/addon-registry', {
    paths: [path.join(__dirname, 'frontend')],
  }),
);

const frontendModule = (name) =>
  require.resolve(name, { paths: [path.join(__dirname, 'frontend')] });

const coreLocation = path.join(__dirname, 'frontend', 'core');

const { registry } = AddonRegistry.init(`${coreLocation}/packages/volto`);

// Extends ESlint configuration for adding the aliases to `src` directories in Volto addons
const addonAliases = Object.keys(registry.packages).map((o) => [
  o,
  registry.packages[o].modulePath,
]);

module.exports = {
  root: true,
  extends: `${coreLocation}/packages/volto/.eslintrc`,
  rules: {
    'import/no-unresolved': 1,
  },
  overrides: [
    {
      files: ['packages/**/*.ts', 'packages/**/*.tsx'],
      extends: [
        frontendModule('eslint-config-react-app'),
        frontendModule('eslint-config-prettier'),
        'plugin:jsx-a11y/recommended',
      ],
      plugins: ['prettier', 'react-hooks', 'jsx-a11y'],
      parser: frontendModule('@typescript-eslint/parser'),
    },
  ],
  settings: {
    'import/resolver': {
      alias: {
        map: [
          ['@plone/volto', `${coreLocation}/packages/volto/src`],
          ['@plone/volto-slate', `${coreLocation}/packages/volto-slate/src`],
          ['@plone/registry', `${coreLocation}/packages/registry/src`],
          ['@portalbrasil/legislativo', path.join(__dirname, 'packages/legislativo/src')],
          ...addonAliases,
        ],
        extensions: ['.js', '.jsx', '.ts', '.tsx', '.json'],
      },
    },
  },
};
