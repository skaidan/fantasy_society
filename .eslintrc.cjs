module.exports = {
  parser: '@typescript-eslint/parser',
  parserOptions: {
    ecmaVersion: 2020,
    sourceType: 'module',
  },
  extends: [
    'eslint:recommended',
    'plugin:@typescript-eslint/recommended',
  ],
  rules: {
    '@typescript-eslint/no-explicit-any': 'error',
    '@typescript-eslint/no-unused-vars': 'error',
    '@typescript-eslint/explicit-member-accessibility': 'off',
    '@typescript-eslint/no-unnecessary-type-assertion': 'off',
    'no-console': 'warn',
  },
  overrides: [
    {
      files: ['tests/**/*.ts'],
      parserOptions: {
        ecmaVersion: 2020,
        sourceType: 'module',
      },
      env: {
        jest: true,
        node: true,
      },
    },
  ],
  ignorePatterns: ['dist', 'coverage', 'node_modules'],
};

