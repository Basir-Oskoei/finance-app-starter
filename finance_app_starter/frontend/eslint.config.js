import js from '@eslint/js'
import globals from 'globals'
import tseslint from '@typescript-eslint/eslint-plugin'
import tsparser from '@typescript-eslint/parser'

export default [
  {files: ['**/*.{ts,tsx}'],
   languageOptions: { parser: tsparser, globals: globals.browser, ecmaVersion: 2020, sourceType: 'module' },
   plugins: { '@typescript-eslint': tseslint },
   rules: { 'no-unused-vars': 'warn' }
  }
]
