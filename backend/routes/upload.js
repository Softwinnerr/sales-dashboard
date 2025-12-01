const express = require('express');
const multer = require('multer');
const path = require('path');
const { exec } = require('child_process');
const fs = require('fs');

const router = express.Router();

const storage = multer.diskStorage({
    destination: (req, file, cb) => {
        const uploadDir = path.join(__dirname, '../uploads');
        if (!fs.existsSync(uploadDir)) {
            fs.mkdirSync(uploadDir, { recursive: true });
        }
        cb(null, uploadDir);
    },
    filename: (req, file, cb) => {
        cb(null, `${Date.now()}-${file.originalname}`);
    }
});

const upload = multer({ storage: storage });

router.post('/upload', upload.single('file'), (req, res) => {
    if (!req.file) {
        return res.status(400).json({ error: 'Aucun fichier reçu' });
    }

    console.log(`📂 Fichier reçu: ${req.file.filename}`);

    const csvPath = req.file.path;
    const scriptPath = path.join(__dirname, '../../analysis/analyze.py');
    const projectRoot = path.join(__dirname, '../..');

    console.log(`🔄 Lancement de l'analyse...`);

    // Lancer Python depuis la racine du projet
    exec(`cd "${projectRoot}" && python3 analysis/analyze.py "${csvPath}"`, (error, stdout, stderr) => {
        fs.unlink(csvPath, () => { });

        if (error) {
            console.error(`❌ Erreur: ${error.message}`);
            return res.status(500).json({ error: stderr });
        }

        console.log(`✅ Analyse terminée`);

        const resultsPath = path.join(__dirname, '../../output/resultats.json');
        const results = JSON.parse(fs.readFileSync(resultsPath, 'utf8'));

        res.json({ success: true, data: results });
    });
});

module.exports = router;