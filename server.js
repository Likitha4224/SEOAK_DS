const express = require('express');
const mongoose = require('mongoose');
const bodyParser = require('body-parser');

const app = express();
app.use(bodyParser.json());

// Connect to MongoDB
mongoose.connect('mongodb://localhost/unauthorized_construction', {
  useNewUrlParser: true,
  useUnifiedTopology: true,
});

// Define a schema and model
const constructionSchema = new mongoose.Schema({
  address: String,
  description: String,
  authorized: { type: Boolean, default: false },
  reportedAt: { type: Date, default: Date.now },
});

const Construction = mongoose.model('Construction', constructionSchema);

// Routes

// Report unauthorized construction
app.post('/report', async (req, res) => {
  const { address, description } = req.body;

  if (!address || !description) {
    return res.status(400).send('Address and description are required');
  }

  const construction = new Construction({
    address,
    description,
    authorized: false,
  });

  try {
    await construction.save();
    res.status(201).send('Unauthorized construction reported');
  } catch (error) {
    res.status(500).send('Internal Server Error');
  }
});

// List all unauthorized constructions
app.get('/unauthorized', async (req, res) => {
  try {
    const constructions = await Construction.find({ authorized: false });
    res.status(200).json(constructions);
  } catch (error) {
    res.status(500).send('Internal Server Error');
  }
});

// Mark construction as authorized
app.patch('/authorize/:id', async (req, res) => {
  const { id } = req.params;

  try {
    const construction = await Construction.findByIdAndUpdate(
      id,
      { authorized: true },
      { new: true }
    );

    if (!construction) {
      return res.status(404).send('Construction not found');
    }

    res.status(200).json(construction);
  } catch (error) {
    res.status(500).send('Internal Server Error');
  }
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(Server is running on port ${PORT});
});