const express = require("express");

const { requireApiKey } = require("./middleware/apiKey");
const { requireSession } = require("./middleware/session");
const health = require("./routes/health");
const orders = require("./routes/orders");
const partners = require("./routes/partners");

const app = express();
app.use(express.json());

app.use("/healthz", health);
app.use("/v1/orders", requireSession, orders);
app.use("/partners", requireApiKey, partners);

module.exports = app;
