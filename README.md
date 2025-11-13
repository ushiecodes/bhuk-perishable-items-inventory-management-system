# भूक - A perishable items inventory management service

##  Overview
Welcome to the **भूक** - A Perishable Items Inventory Management Service! This project is designed to help you manage your inventory of perishable items efficiently. Whether you're a small business owner, a farmer, or a retailer, भूक provides a simple and effective way to track your inventory, manage subscriptions, and ensure that your items are always fresh and in stock.

### Key Features
- **Inventory Management**: Add, view, edit, and delete items in your inventory.
- **Subscription Management**: Track and update your subscription plans.
- **User Authentication**: Secure login and signup functionality.
- **Easy to Use**: Intuitive command-line interface for quick and easy navigation.

### Who This Project Is For
- Business owners and retailers
- Farmers and producers
- Anyone looking to manage perishable items efficiently

##  Features
-  **Inventory Tracking**: Keep track of your items' quantities, prices, and expiry dates.
-  **Secure Authentication**: Protect your data with secure login and signup.
-  **Subscription Management**: Easily manage and update your subscription plans.
-  **User-Friendly Interface**: Simple command-line interface for easy navigation.

##  Tech Stack
- **Programming Language**: Python
- **Database**: MySQL
- **Libraries**: `mysql-connector-python`, `datetime`, `bcrypt`, `python-dotenv`

##  Installation

### Prerequisites
- Python 3.8 or later
- MySQL server

### Quick Start (READ CAREFULLY)
```bash
# Clone the repository in a directory of your choice (e.g., ~/Documents)
git clone https://github.com/ushiecodes/bhuk-piims.git

# Navigate to the project directory
cd bhuk-piims

# Install the required dependencies
pip install -r requirements.txt

# Nagivate to the directory one step up
cd ..

# Set up your MySQL database
# Create a database and user for the application (refer to bhuk-piims/db/config.txt)
# Update the database configuration in the .env file (bhuk-piims/db/.env)

# Run the application in Terminal only
python -m bhuk-piims.src.homePage
```

## Usage

### Basic Usage (AFTER INITIAL SETUP)
```bash
# DO NOT NAGIVATE to the project directory (bhuk-piims/)
# INSTEAD: NAVIGATE TO the directory one step up
# example: if your path is ~/Documents/bhuk-piims, then
cd ..

# Run the applicationm in Terminal only
python -m bhuk-piims.src.homePage

# Follow the on-screen instructions to log in, sign up, or exit
```

### Advanced Usage
- **View Inventory**: Use the `View Inventory` option in the main menu to see a list of all your items.
- **Edit Inventory**: Use the `Edit Inventory` option to update the details of an existing item.
- **Delete Items**: Use the `Delete Items` option to remove items from your inventory.
- **Manage Subscriptions**: Use the `View Subscriptions` option to view and update your subscription plans.

## Main Project Structure
```
bhuk-piims/
├── src/
│   ├── __init__.py
│   ├── homePage.py
│   ├── menu.py
│   └── config.txt
├── auth/
│   ├── __init__.py
│   ├── logIn.py
│   └── SignUp.py
├── db/
│   ├── __init__.py
│   ├── query.py
│   ├── server.py
│   └──.env
├── utils/
│   ├── __init__.py
│   ├── deleteInventory.py
│   ├── editInventory.py
│   ├── insertItems.py
│   ├── viewInventory.py
│   └── viewSubscriptions.py
├── .gitignore
├── requirements.txt
├── README.md

```

##  Configuration
- **Environment Variables**: Create the `.env` file with your MySQL database credentials.
- **Database Configuration**: Ensure your MySQL server is running and the database is set up correctly.

##  Contributing
We welcome contributions! Here's how you can get involved:

### Development Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/ushiecodes/bhuk-piims.git
   cd bhuk-piims
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your MySQL database (refer to bhuk-piims/db/config.txt):
   - Create a database and user for the application.
   - Update the database configuration and Create the `.env` file (bhuk-piims/db/.env) with your credentials.

4. Set up your branch and commit:
   ```bash
   git checkout -b <your-branch-name>
   git add .
   git commit -m "Initial commit"
   git push --set-upstream origin <your-branch-name>
   ```

5. Navigate to the directory one step up (ALWAYS TO RUN THE APPLICATION)
   ```bash
   cd ..
   ```

6. Run the application in Terminal only
   ```bash
   python -m bhuk-piims.src.homePage
   ```

### Code Style Guidelines
- Follow PEP 8 style guidelines.
- Use meaningful variable and function names.
- Add comments to explain complex logic.

### Pull Request Process
1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Make your changes and commit them with clear, concise messages.
4. Push your branch to your fork.
5. Open a pull request and describe the changes you made.

##  License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

##  Authors 
- **Maintainer**: Utkarsh Kamat

##  Issues & Support
- **Report Issues**: If you encounter any issues, please open a new issue on the GitHub repository.
- **Get Help**: Feel free to ask questions or seek help in the repository's Issues section.

##  Roadmap
- **Planned Features**:
  - Add support for multiple users.
  - Implement a web interface.
  - Add notifications for expiring items.

- **Future Improvements**:
  - Enhance the user interface.
  - Add more advanced analytics and reporting features.

---

**Badges**  
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)