# JWT Generator Tool

<div align="center">

![JWT Generator](https://img.shields.io/badge/JWT-Generator-blue?style=for-the-badge&logo=jsonwebtokens)
![Python](https://img.shields.io/badge/Python-3.7+-green?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

**Professional JWT Token Generator for Garena Guest Accounts**

*Extract guest accounts from .dat files and generate JWT tokens with ease*

</div>

---

## 🎯 Features

- **📁 DAT File Processing**: Extract guest account credentials from Garena .dat files
- **🔐 JWT Token Generation**: Generate JWT tokens using extracted UID and password combinations
- **🎨 Colored Terminal Output**: Beautiful colored interface for better user experience
- **📊 Progress Tracking**: Real-time progress indicators during token generation
- **📝 Error Logging**: Comprehensive error logging for failed operations
- **💾 Multiple Output Formats**: Save results in JSON format with automatic file naming
- **🔄 Batch Processing**: Process multiple accounts simultaneously

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the repository**
   ```bash
   git clone <repository-url>
   cd JWT-Generator-Tool
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

## 📖 Usage Guide

### Main Menu Options

The tool provides two main functionalities:

#### 1. Extract Accounts from .dat Files
- **Purpose**: Extract guest account credentials from Garena .dat files
- **Input**: Folder path containing .dat files
- **Output**: JSON file with extracted UID and password combinations
- **File Format**: `output.json` (or `output(n).json` if file exists)

#### 2. Generate Tokens from JSON File
- **Purpose**: Generate JWT tokens using extracted account credentials
- **Input**: JSON file with account data
- **Output**: 
  - `jwt_tokens.json`: Successfully generated tokens
  - `error_list.txt`: List of failed operations (if any)

### Step-by-Step Workflow

1. **Prepare your .dat files**
   - Place all Garena .dat files in a single folder
   - Ensure files contain valid guest account information

2. **Extract accounts**
   - Choose option `1` from the main menu
   - Enter the folder path containing your .dat files
   - The tool will extract and save account data to a JSON file

3. **Generate tokens**
   - Choose option `2` from the main menu
   - Enter the path to the generated JSON file
   - The tool will process all accounts and generate JWT tokens

4. **Review results**
   - Check `jwt_tokens.json` for successful tokens
   - Review `error_list.txt` for any failed operations

## 📁 File Structure

```
JWT Generator Tool/
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── README.md           # This documentation
└── termux.sh           # Termux installation script (optional)
```

## 🔧 Configuration

### Dependencies

The tool requires the following Python packages:

- `requests`: HTTP library for API calls
- `colorama`: Cross-platform colored terminal output

### API Endpoint

The tool uses the following API endpoint for token generation:
```
https://rafid-jwt-source.vercel.app/token?uid={uid}&password={password}
```

## 🎨 Color Coding

The application uses color-coded output for better user experience:

- **🟢 Green**: Success messages and completed operations
- **🔴 Red**: Error messages and failed operations
- **🟡 Yellow**: Warning messages and error logs
- **🔵 Blue**: Separators and dividers
- **🟣 Magenta**: Headers and titles
- **⚪ White**: Menu options
- **🔵 Cyan**: User input prompts

## 📊 Output Formats

### Account Extraction Output
```json
[
    {
        "uid": "guest_uid_here",
        "password": "guest_password_here"
    }
]
```

### Token Generation Output
```json
[
    {
        "token": "generated_jwt_token_here"
    }
]
```

### Error Log Format
```
UID: guest_uid | ERROR: HTTP 404
UID: guest_uid | ERROR: Token missing
UID: guest_uid | EXCEPTION: Connection timeout
```

## 🛠️ Troubleshooting

### Common Issues

1. **"Invalid folder path"**
   - Ensure the folder path is correct and accessible
   - Use absolute paths if necessary

2. **"File not found"**
   - Verify the JSON file path is correct
   - Check file permissions

3. **Connection errors during token generation**
   - Check your internet connection
   - Verify the API endpoint is accessible
   - Review error logs for specific issues

4. **No accounts found**
   - Ensure .dat files contain valid guest account information
   - Check file encoding (should be UTF-8)

### Error Handling

The tool includes comprehensive error handling:
- File reading errors are logged with file names
- Network errors are captured and logged
- Invalid account data is skipped with warnings
- All errors are saved to `error_list.txt` for review

## 🔒 Security Considerations

- **Local Processing**: All data processing occurs locally on your machine
- **No Data Storage**: The tool does not store or transmit account credentials
- **Temporary Files**: Generated files should be handled securely
- **API Security**: Ensure you trust the JWT generation API endpoint

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Rafid** - [@rafid870](https://github.com/rafid870)

## 🙏 Acknowledgments

- Garena for the guest account system
- The Python community for excellent libraries
- Contributors and users of this tool

---

<div align="center">

**⭐ Star this repository if you find it helpful!**

*Made with ❤️ for the gaming community*

</div> 