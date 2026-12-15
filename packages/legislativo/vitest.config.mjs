import { defineConfig } from 'vitest/config';
// The add-on sits in packages/, outside frontend/: Node does not find the
// dependencies of the frontend from here, so they are resolved from it.
import voltoVitestConfig from '../../frontend/node_modules/@plone/volto/vitest.config.mjs';
import { createRequire } from 'module';
import path from 'path';

const require = createRequire(
  path.resolve(__dirname, '../../frontend/package.json'),
);

// Volto add-ons ship their sources in `src/`; webpack aliases the package
// name to that folder, so tests need the same aliases.
const addonSrc = (name) =>
  path.join(path.dirname(require.resolve(`${name}/package.json`)), 'src');

// Dependências do tema, resolvidas a partir do pacote do tema.
const themeRequire = createRequire(
  require.resolve('@simplesconsultoria/volto-light-theme/package.json'),
);
const themeDepSrc = (name) =>
  path.join(path.dirname(themeRequire.resolve(`${name}/package.json`)), 'src');

const aliases = {
  '@plone/volto': path.resolve(__dirname, '../../frontend/core/packages/volto/src'), // Add paths accordingly
  '@portalbrasil/legislativo': path.resolve(__dirname, './src'), // Add paths accordingly
  '@eeacms/volto-pdf-block': addonSrc('@eeacms/volto-pdf-block'),
  '@plonegovbr/volto-vlibras': addonSrc('@plonegovbr/volto-vlibras'),
  '@simplesconsultoria/volto-light-theme': addonSrc(
    '@simplesconsultoria/volto-light-theme',
  ),
  '@kitconcept/volto-light-theme': themeDepSrc('@kitconcept/volto-light-theme'),
};

// Each Volto test project declares its own aliases, which take precedence
// over the top-level ones, so ours are merged into every project.
const projects = voltoVitestConfig.test.projects.map((project) => ({
  ...project,
  server: { fs: { allow: [path.resolve(__dirname, "../../frontend"), __dirname] } },
  resolve: {
    ...project.resolve,
    alias: { ...project.resolve?.alias, ...aliases },
  },
}));

export default defineConfig({
  // Vite serves the setup files of Volto from the frontend, outside this package.
  server: {
    fs: { allow: [path.resolve(__dirname, "../../frontend"), __dirname] },
  },
  ...voltoVitestConfig,
  resolve: {
    alias: aliases,
  },
  test: {
    ...voltoVitestConfig.test,
    projects,
  },
});
