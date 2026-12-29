
import streamlit as st
import os
import sys
import importlib.util
from google import genai
from dotenv import load_dotenv

load_dotenv(override=True)

# Gemini configuration
MODEL_NAME = "gemini-3.8-flash"


def check_python_version():
    """Check Python version."""
    if sys.version_info < (3, 9):
        return "❌ Python 3.9 or higher is required."

    return f"✅ Python version {sys.version.split()[0]}"


def check_env_var():
    """Check Gemini API key."""
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return None, "❌ Missing GEMINI_API_KEY."

    return api_key.strip(), "✅ GEMINI_API_KEY found."


def check_dependency(package_name):
    """Check installed dependencies."""
    try:
        package_name = (
            package_name.split("==")[0]
            .split("<")[0]
            .split(">")[0]
            .split("~")[0]
            .strip()
        )

        # Map pip package names to import names
        import_names = {
            "google-genai": "google.genai",
            "python-dotenv": "dotenv",
        }

        module_name = import_names.get(
            package_name, package_name.replace("-", "_")
        )

        spec = importlib.util.find_spec(module_name)

        if spec is None:
            return f"❌ Missing dependency: {package_name}"

        return f"✅ {package_name} is installed."

    except Exception as e:
        return f"❓ Could not check {package_name}: {e}"


def get_required_packages():
    """Read requirements.txt."""
    required_packages = []

    try:
        with open("requirements.txt", "r") as file:
            for line in file:
                line = line.strip()

                if line and not line.startswith("#"):
                    required_packages.append(line)

    except FileNotFoundError:
        st.error("❌ requirements.txt not found.")

    return required_packages


def check_gemini_connection():
    """Check Gemini API connectivity."""

    api_key, status = check_env_var()

    if not api_key:
        st.error(status)
        return

    st.success(status)

    st.write(f"Configured model: `{MODEL_NAME}`")

    try:
        client = genai.Client(api_key=api_key)

        with st.spinner("Connecting to Gemini API..."):

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents="Reply with exactly: Gemini API connected."
            )

        if response and response.text:
            st.success("✅ Gemini API is reachable!")
            st.write("Test response:", response.text)

        else:
            st.warning("⚠️ API responded without text.")

    except Exception as e:
        st.error(f"❌ Gemini API Error: {e}")


def run_health_check():
    """Run all system health checks."""

    st.subheader("System Health Check")

    # Python check
    st.markdown("##### 🐍 Checking Python Version...")
    st.text(check_python_version())

    # API key check
    st.markdown("##### 🔑 Checking Google API Key...")
    check_gemini_connection()

    # Dependencies check
    st.markdown("##### 📦 Checking Required Libraries...")

    required_packages = get_required_packages()

    if required_packages:
        for package in required_packages:
            st.text(check_dependency(package))

    st.markdown("##### ✅ Health Check Completed.")


def main():

    st.title("AI Report Generator")

    st.markdown(
        "An automated system for generating professional "
        "reports from raw data."
    )

    if st.button("Run System Health Check"):
        run_health_check()

    st.divider()

    st.header("Upload Your Data")

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"]
    )

    if uploaded_file:
        st.success("File uploaded successfully!")
        st.write("Filename:", uploaded_file.name)


if __name__ == "__main__":
    main()
