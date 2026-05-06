# Quantum Machine Learning for Classification - Mushroom Classifier

A quantum machine learning application that uses **Variational Quantum Classifiers (VQC)** and **Quantum Neural Networks (QNN)** to classify mushrooms as edible or poisonous. This project combines quantum computing via IBM Qiskit with a Flask web application for user-friendly predictions.

## 🎯 Project Overview

This project implements quantum machine learning algorithms for binary classification tasks on the mushroom dataset. It demonstrates the practical application of quantum computing in machine learning, featuring:

- **Quantum Virtual Circuit (VQC)**: A hybrid quantum-classical classifier
- **22 Mushroom Features**: Classification based on physical characteristics
- **Web Interface**: Interactive Flask application for making predictions
- **QRAC Encoding**: Quantum Random Access Codes for feature preprocessing

## 🏗️ Project Structure

```
├── app.py                          # Flask web application
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Docker containerization
├── mushrooms.csv                   # Training dataset
├── vqc_predictions.csv            # Model predictions output
├── Quantum_Machine_Learning_for_Classification_(qvc,_qnn)_Tasks.ipynb  # Training notebook
├── templates/                      # HTML templates
│   ├── base.html                  # Base template
│   ├── home.html                  # Homepage
│   ├── index.html                 # Prediction interface
│   ├── result.html                # Prediction results
│   ├── about.html                 # Project information
│   └── contact.html               # Contact page
├── static/                        # Static assets
│   └── style.css                  # Stylesheet
└── qiskit_env/                    # Python virtual environment
```

## 📋 Features

- **Binary Classification**: Predicts whether a mushroom is edible or poisonous
- **22 Classification Features**: Including cap shape, color, odor, gill characteristics, and more
- **Quantum Algorithm**: Leverages quantum computing via IBM Qiskit
- **Web Interface**: User-friendly form for entering mushroom characteristics
- **Batch Predictions**: Process multiple mushroom samples via CSV upload

### Mushroom Features

The classifier evaluates:
- Cap characteristics (shape, surface, color)
- Gill properties (attachment, spacing, size, color)
- Stalk attributes (shape, root, surface, color)
- Veil features (type, color)
- Ring characteristics (number, type)
- Environmental data (spore print color, population, habitat, odor, bruises)

## 🔧 Installation

### Prerequisites
- Python 3.10 or higher
- Virtual environment manager (venv or conda)

### Setup

1. **Clone or navigate to the project directory**:
   ```bash
   cd "d:\Quantum\project"
   ```

2. **Create and activate the virtual environment**:
   ```bash
   # Using the provided qiskit_env
   qiskit_env\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   **Dependencies**:
   - Flask: Web framework
   - Qiskit (1.2.4): Quantum computing framework
   - Qiskit Machine Learning (0.8.4): Quantum ML algorithms
   - Qiskit Aer GPU (0.15.1): Quantum simulator
   - scikit-learn: Classical ML utilities
   - pandas & numpy: Data processing
   - joblib: Model serialization

## 🚀 Usage

### Run the Flask Web Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

**Interface Pages**:
- `/` - Homepage
- `/prediction` - Make a prediction (interactive form)
- `/about` - Project information
- `/contact` - Contact information

### Training the Model

Open and run the Jupyter notebook:
```bash
jupyter notebook "Quantum_Machine_Learning_for_Classification_(qvc,_qnn)_Tasks.ipynb"
```

This notebook contains:
- Data loading and preprocessing
- Feature encoding and scaling
- VQC model training
- Quantum circuit design and optimization
- Performance evaluation metrics

## 🐳 Docker Deployment

Build and run the application in Docker:

```bash
docker build -t quantum-ml-classifier .
docker run -p 5000:5000 quantum-ml-classifier
```

## 📊 Model Details

### Variational Quantum Classifier (VQC)
- Hybrid quantum-classical algorithm
- Trainable quantum circuit with parameterized gates
- Classical optimization of quantum circuit parameters
- Supports batch predictions

### Feature Encoding

The model uses **QRAC (Quantum Random Access Codes)** encoding:
- Encodes classical features into quantum states
- Normalizes feature blocks to preserve quantum properties
- Reduces dimensionality for quantum circuit efficiency

### Training Data

- **Dataset**: UCI Mushroom Dataset
- **Classes**: Edible (e) vs. Poisonous (p)
- **Features**: 22 categorical mushroom characteristics
- **Preprocessing**: Label encoding with scikit-learn

## 📈 Dataset Information

**File**: `mushrooms.csv`

The dataset contains samples of mushroom characteristics with binary classification labels. Features are categorical and encoded during preprocessing.

**Output**: `vqc_predictions.csv` - Contains model predictions on test or prediction data

## 🔬 Quantum Computing Stack

- **Framework**: IBM Qiskit 1.2.4
- **ML Module**: Qiskit Machine Learning 0.8.4
- **Simulator**: Qiskit Aer GPU 0.15.1 (GPU-accelerated quantum simulation)

## 📝 Model Persistence

Trained models are serialized and loaded at runtime:
- `vqc.pkl` - Trained VQC classifier
- `encoders.pkl` - Feature label encoders
- `target_encoder.pkl` - Target label encoder

## 🛠️ Development

### Prerequisites for Development
- Git
- Python 3.10+
- VS Code or IDE with Python support

### Project Workflow

1. **Data Exploration**: Analyze mushroom dataset in Jupyter notebook
2. **Model Training**: Train VQC and QNN models in notebook
3. **Model Serialization**: Save trained models as pickle files
4. **Web Deployment**: Run Flask app for predictions
5. **Docker Containerization**: Package for production deployment

## 📦 Dependencies

```
flask
numpy
pandas
joblib
scikit-learn
qiskit==1.2.4
qiskit-machine-learning==0.8.4
qiskit-aer-gpu==0.15.1
```

## 🎓 Learning Resources

- [IBM Qiskit Documentation](https://qiskit.org/documentation/)
- [Qiskit Machine Learning Guide](https://qiskit-machine-learning.readthedocs.io/)
- [Variational Quantum Classifiers](https://arxiv.org/abs/1804.11326)
- [Quantum Machine Learning](https://arxiv.org/abs/2006.09904)

## ⚙️ Configuration

- **Flask Secret Key**: Set in `app.py` for session management
- **Quantum Backend**: Uses Qiskit Aer GPU simulator (CPU fallback available)
- **Feature Set**: 22 mushroom characteristics (configurable in app.py)

## 📧 Contact & Support

For questions, issues, or contributions related to this quantum machine learning project, please refer to the Contact page in the web application.

## 🔐 License

This project is for educational and research purposes in quantum machine learning.

## 🙏 Acknowledgments

- IBM Qiskit Community for quantum computing framework
- UCI Machine Learning Repository for the mushroom dataset
- Flask community for the web framework

---

**Last Updated**: March 2026
