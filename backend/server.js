const express = require('express');
const cors = require('cors');
const path = require('path');
const uploadRoutes = require('./routes/upload');

const app = express();
const PORT = 3000;

app.use(cors());
app.use(express.json());
app.use('/output', express.static(path.join(__dirname, '../output')));

app.get('/', (req, res) => {
    res.json({ message: 'Sales Dashboard API', status: 'running' });
});

app.use('/api', uploadRoutes);

app.listen(PORT, () => {
    console.log('');
    console.log('='.repeat(50));
    console.log('SALES DASHBOARD API');
    console.log(`✓ Serveur démarré sur http://localhost:${PORT}`);
    console.log('='.repeat(50));
});