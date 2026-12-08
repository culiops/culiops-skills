const router = require("express").Router();

router.get("/catalog", (req, res) => res.json({ partner: req.partner.id, items: [] }));
router.post("/orders", (req, res) => res.status(202).json({ accepted: true }));

module.exports = router;
