const { findPartnerByKey } = require("../partners/keys");

function requireApiKey(req, res, next) {
  const key = req.get("x-api-key");
  if (!key) return res.status(401).json({ error: "missing api key" });
  const partner = findPartnerByKey(key);
  if (!partner) return res.status(403).json({ error: "invalid api key" });
  req.partner = partner;
  return next();
}

module.exports = { requireApiKey };
