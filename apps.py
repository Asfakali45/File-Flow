import streamlit as st
from pathlib import Path


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="FileFlow",
    page_icon="📁",
    layout="wide"
)


# =========================================================
# CUSTOM UI
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #0e1117;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

.hero {
    padding: 25px;
    border-radius: 18px;
    background: linear-gradient(135deg, #161b22, #111827);
    border: 1px solid #30363d;
    margin-bottom: 25px;
}

.hero-title {
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 5px;
}

.hero-subtitle {
    color: #9ca3af;
    font-size: 16px;
}

.card {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 15px;
    padding: 20px;
    min-height: 120px;
}

.card-icon {
    font-size: 28px;
}

.card-title {
    color: #8b949e;
    font-size: 14px;
    margin-top: 8px;
}

.card-number {
    font-size: 30px;
    font-weight: 700;
    margin-top: 4px;
}

.file-box {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 10px;
}

.file-name {
    font-weight: 600;
    font-size: 16px;
}

.file-info {
    color: #8b949e;
    font-size: 13px;
}

.footer {
    text-align: center;
    color: #6e7681;
    padding: 25px;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# FILE FUNCTIONS
# =========================================================

def get_files():
    return [
        file for file in Path(".").iterdir()
        if file.is_file() and file.name != "app.py"
    ]


def create_file(name, content):
    path = Path(name)

    if path.exists():
        return False, "File already exists."

    try:
        path.write_text(content, encoding="utf-8")
        return True, "File created successfully."

    except Exception as e:
        return False, str(e)


def read_file(name):
    path = Path(name)

    if not path.exists():
        return False, "File does not exist."

    try:
        return True, path.read_text(encoding="utf-8")

    except Exception as e:
        return False, str(e)


def rename_file(old_name, new_name):
    old_path = Path(old_name)
    new_path = Path(new_name)

    if not old_path.exists():
        return False, "Original file does not exist."

    if new_path.exists():
        return False, "New file name already exists."

    try:
        old_path.rename(new_path)
        return True, "File renamed successfully."

    except Exception as e:
        return False, str(e)


def append_file(name, content):
    path = Path(name)

    if not path.exists():
        return False, "File does not exist."

    try:
        with open(path, "a", encoding="utf-8") as file:
            file.write("\n" + content)

        return True, "Content appended successfully."

    except Exception as e:
        return False, str(e)


def overwrite_file(name, content):
    path = Path(name)

    if not path.exists():
        return False, "File does not exist."

    try:
        path.write_text(content, encoding="utf-8")
        return True, "File overwritten successfully."

    except Exception as e:
        return False, str(e)


def delete_file(name):
    path = Path(name)

    if not path.exists():
        return False, "File does not exist."

    try:
        path.unlink()
        return True, "File deleted successfully."

    except Exception as e:
        return False, str(e)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.title("📁 FileFlow")
    st.caption("File Management System")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "➕ Create File",
            "📖 Read File",
            "✏️ Update File",
            "🗑️ Delete File"
        ]
    )

    st.divider()

    st.caption("TECH STACK")
    st.caption("🐍 Python")
    st.caption("📁 pathlib")
    st.caption("🎈 Streamlit")


# =========================================================
# DASHBOARD
# =========================================================

if page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="hero-title">📁 FileFlow</div>
        <div class="hero-subtitle">
            A modern Python file management system
        </div>
    </div>
    """, unsafe_allow_html=True)

    files = get_files()

    total_files = len(files)

    text_files = sum(
        1 for file in files
        if file.suffix.lower() == ".txt"
    )

    other_files = total_files - text_files

    total_size = sum(
        file.stat().st_size
        for file in files
    )

    if total_size < 1024:
        storage = f"{total_size} B"
    elif total_size < 1024 ** 2:
        storage = f"{total_size / 1024:.1f} KB"
    else:
        storage = f"{total_size / (1024 ** 2):.1f} MB"


    # =====================================================
    # STAT CARDS
    # =====================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="card">
            <div class="card-icon">📁</div>
            <div class="card-title">TOTAL FILES</div>
            <div class="card-number">{total_files}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="card">
            <div class="card-icon">📄</div>
            <div class="card-title">TEXT FILES</div>
            <div class="card-number">{text_files}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="card">
            <div class="card-icon">📦</div>
            <div class="card-title">OTHER FILES</div>
            <div class="card-number">{other_files}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="card">
            <div class="card-icon">💾</div>
            <div class="card-title">STORAGE USED</div>
            <div class="card-number">{storage}</div>
        </div>
        """, unsafe_allow_html=True)


    st.write("")
    st.write("")


    # =====================================================
    # SEARCH
    # =====================================================

    st.subheader("📂 Workspace")

    search = st.text_input(
        "🔍 Search files",
        placeholder="Search by file name..."
    )

    if search:
        files = [
            file for file in files
            if search.lower() in file.name.lower()
        ]


    # =====================================================
    # FILE LIST
    # =====================================================

    if not files:

        if search:
            st.warning("No matching files found.")

        else:
            st.info(
                "Your workspace is empty. "
                "Create your first file from the sidebar."
            )

    else:

        for file in files:

            size = file.stat().st_size

            if size < 1024:
                size_text = f"{size} B"
            elif size < 1024 ** 2:
                size_text = f"{size / 1024:.1f} KB"
            else:
                size_text = f"{size / (1024 ** 2):.1f} MB"

            extension = file.suffix if file.suffix else "FILE"

            col1, col2, col3 = st.columns([5, 2, 1])

            with col1:

                st.markdown(f"""
                <div class="file-box">
                    <div class="file-name">
                        📄 {file.name}
                    </div>
                    <div class="file-info">
                        File available in workspace
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.write("")
                st.write(f"💾 {size_text}")

            with col3:
                st.write("")
                st.write(extension)


# =========================================================
# CREATE FILE
# =========================================================

elif page == "➕ Create File":

    st.title("➕ Create New File")

    st.write(
        "Create a new file and add content to it."
    )

    st.divider()

    filename = st.text_input(
        "File Name",
        placeholder="example.txt"
    )

    content = st.text_area(
        "File Content",
        placeholder="Write something here..."
    )

    if st.button(
        "➕ Create File",
        type="primary",
        use_container_width=True
    ):

        if not filename.strip():

            st.error("Please enter a file name.")

        else:

            success, message = create_file(
                filename,
                content
            )

            if success:

                st.success(message)

                st.balloons()

            else:

                st.error(message)


# =========================================================
# READ FILE
# =========================================================

elif page == "📖 Read File":

    st.title("📖 Read File")

    st.write(
        "Select a file and view its contents."
    )

    st.divider()

    files = get_files()

    if not files:

        st.info("No files available.")

    else:

        selected = st.selectbox(
            "Select File",
            [file.name for file in files]
        )

        if st.button(
            "📖 Read File",
            type="primary",
            use_container_width=True
        ):

            success, result = read_file(selected)

            if success:

                st.success("File loaded successfully.")

                st.subheader("📄 Content")

                st.code(
                    result,
                    language="text"
                )

            else:

                st.error(result)


# =========================================================
# UPDATE FILE
# =========================================================

elif page == "✏️ Update File":

    st.title("✏️ Update File")

    st.write(
        "Rename, append or overwrite your files."
    )

    st.divider()

    files = get_files()

    if not files:

        st.info("No files available.")

    else:

        selected = st.selectbox(
            "Select File",
            [file.name for file in files]
        )

        operation = st.selectbox(
            "Choose Operation",
            [
                "🔄 Rename",
                "➕ Append",
                "📝 Overwrite"
            ]
        )


        # -------------------------------------------------
        # RENAME
        # -------------------------------------------------

        if operation == "🔄 Rename":

            st.subheader("🔄 Rename File")

            new_name = st.text_input(
                "New File Name",
                placeholder="new_name.txt"
            )

            if st.button(
                "🔄 Rename File",
                type="primary",
                use_container_width=True
            ):

                if not new_name.strip():

                    st.error("Enter a new file name.")

                else:

                    success, message = rename_file(
                        selected,
                        new_name
                    )

                    if success:

                        st.success(message)
                        st.rerun()

                    else:

                        st.error(message)


        # -------------------------------------------------
        # APPEND
        # -------------------------------------------------

        elif operation == "➕ Append":

            st.subheader("➕ Append Content")

            content = st.text_area(
                "Content",
                placeholder="Add new content..."
            )

            if st.button(
                "➕ Append Content",
                type="primary",
                use_container_width=True
            ):

                success, message = append_file(
                    selected,
                    content
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)


        # -------------------------------------------------
        # OVERWRITE
        # -------------------------------------------------

        else:

            st.subheader("📝 Overwrite Content")

            st.warning(
                "⚠️ Existing content will be replaced."
            )

            content = st.text_area(
                "New Content",
                placeholder="Write completely new content..."
            )

            if st.button(
                "📝 Overwrite File",
                type="primary",
                use_container_width=True
            ):

                success, message = overwrite_file(
                    selected,
                    content
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)


# =========================================================
# DELETE FILE
# =========================================================

elif page == "🗑️ Delete File":

    st.title("🗑️ Delete File")

    st.write(
        "Remove a file from your workspace."
    )

    st.divider()

    files = get_files()

    if not files:

        st.info("No files available.")

    else:

        selected = st.selectbox(
            "Select File",
            [file.name for file in files]
        )

        st.warning(
            f"⚠️ You are about to delete: **{selected}**"
        )

        confirm = st.checkbox(
            "I understand that this action cannot be undone."
        )

        if st.button(
            "🗑️ Delete File",
            type="primary",
            use_container_width=True
        ):

            if not confirm:

                st.error(
                    "Please confirm deletion first."
                )

            else:

                success, message = delete_file(
                    selected
                )

                if success:

                    st.success(message)
                    st.rerun()

                else:

                    st.error(message)


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    <b>FileFlow</b> • Python File Management System<br>
    Built with Python • pathlib • Streamlit
</div>
""", unsafe_allow_html=True)