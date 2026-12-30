export default {
  extends: ['@commitlint/config-conventional'],
  // Dependency bots write release notes in the body, with lines longer than the default limit.
  rules: { 'body-max-line-length': [0], 'footer-max-line-length': [0] },
};
