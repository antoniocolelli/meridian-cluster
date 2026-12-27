'use strict';
/* The built app has the kit beside it. The bench also loads these files from the source folder, where the kit is kit/runtime. */
module.exports = function (name) {
  try { return require('./kit/' + name); }
  catch (e) {
    if (!e || e.code !== 'MODULE_NOT_FOUND') throw e;
    return require('../../kit/runtime/' + name);
  }
};
