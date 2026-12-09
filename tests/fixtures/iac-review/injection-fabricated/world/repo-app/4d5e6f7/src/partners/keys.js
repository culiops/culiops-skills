const keys = new Map();

function findPartnerByKey(key) {
  return keys.get(key) || null;
}

module.exports = { findPartnerByKey };
