# ♻️ RecycleVision - Garbage Classification

A machine learning web application that classifies garbage images into different recycling categories using deep learning.

## 🚀 Features

- **Image Classification**: Classifies garbage images into 6 categories:
  - Cardboard
  - Glass
  - Metal
  - Paper
  - Plastic
  - Trash
- **Web Interface**: Built with Streamlit for easy-to-use web interface
- **Real-time Prediction**: Instant classification with confidence scores
- **Multiple Image Formats**: Supports JPG, PNG, and JPEG formats

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python
- **Machine Learning**: TensorFlow/Keras
- **Image Processing**: PIL (Python Imaging Library)
- **Numerical Computing**: NumPy

## 📦 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Mini-Project-3
```

2. Create and activate virtual environment:
```bash
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Running the Application

1. Ensure the model file is in the `models/` directory:
   - `models/garbage_model.h5`

2. Run the Streamlit app:
```bash
streamlit run app.py
```

3. Open your browser and navigate to `http://localhost:8501`

## 📁 Project Structure

```
Mini-Project-3/
├── app.py                    # Main Streamlit application
├── models/
│   └── garbage_model.h5     # Trained TensorFlow model
├── dataset/                  # Dataset files and metadata
├── garbage_classification.ipynb  # Jupyter notebook for model training
├── test.jpg                  # Sample test image
├── README.md                 # This file
├── LICENSE                   # MIT License
└── .gitignore               # Git ignore file
```

## 🎯 How to Use

1. Open the web application in your browser
2. Click on "Upload Garbage Image" button
3. Select an image file (JPG, PNG, or JPEG)
4. View the classification result with confidence score

## 🤖 Model Information

- **Input Size**: 224x224 pixels
- **Classes**: 6 (cardboard, glass, metal, paper, plastic, trash)
- **Model Format**: TensorFlow/Keras H5 file

## 📊 Dataset

The application uses a garbage classification dataset with images organized into the 6 categories mentioned above. The dataset files are stored in the `dataset/` directory.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Dataset providers for the garbage classification images
- TensorFlow and Streamlit communities for excellent documentation and tools
