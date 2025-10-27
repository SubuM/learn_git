import streamlit as st

st.set_page_config(page_title="Git Quest", page_icon="🎮", layout="wide")

# Initialize session state
if 'level' not in st.session_state:
    st.session_state.level = 0
    st.session_state.score = 0
    st.session_state.commits = []
    st.session_state.branches = ['main']
    st.session_state.current_branch = 'main'
    st.session_state.staging_area = []
    st.session_state.working_dir = ['README.md', 'app.py', 'config.json']
    st.session_state.command_history = []
    st.session_state.feedback = ''

# Level definitions
levels = [
    {
        "title": "Level 1: Your First Commit",
        "description": "Learn to stage files and make your first commit!",
        "goal": "Stage 'README.md' and commit it with message 'Initial commit'",
        "hints": ["First, click 'Stage' next to a file", "Then write a commit message and click 'Commit'"]
    },
    {
        "title": "Level 2: Multiple Commits",
        "description": "Make 3 different commits to build your project history",
        "goal": "Create 3 commits with different messages",
        "hints": ["Each commit needs staged files", "Try committing different files"]
    },
    {
        "title": "Level 3: Branch Out",
        "description": "Create a new branch and switch to it",
        "goal": "Create a 'feature' branch and switch to it",
        "hints": ["Enter 'feature' in the branch name field", "Click 'Create Branch', then 'Switch' to it"]
    },
    {
        "title": "Level 4: Branch Work",
        "description": "Make commits on your feature branch",
        "goal": "Make 2 commits while on the 'feature' branch",
        "hints": ["Make sure you're on feature branch", "Stage and commit like before"]
    },
    {
        "title": "Level 5: Git Master!",
        "description": "Merge your feature branch back to main",
        "goal": "Switch to main and merge the feature branch",
        "hints": ["First switch to main branch", "Then click 'Merge' next to feature branch"]
    }
]

def check_level_complete():
    level = st.session_state.level
    if level == 0:
        return (len(st.session_state.commits) > 0 and 
                st.session_state.commits[-1]['message'] == 'Initial commit')
    elif level == 1:
        return len(st.session_state.commits) >= 3
    elif level == 2:
        return ('feature' in st.session_state.branches and 
                st.session_state.current_branch == 'feature')
    elif level == 3:
        feature_commits = [c for c in st.session_state.commits if c['branch'] == 'feature']
        return len(feature_commits) >= 2
    elif level == 4:
        return (st.session_state.current_branch == 'main' and 
                any(c['type'] == 'merge' for c in st.session_state.commits))
    return False

def stage_file(file):
    if file not in st.session_state.staging_area:
        st.session_state.staging_area.append(file)
        st.session_state.command_history.append(f"$ git add {file}")
        st.session_state.feedback = f"✓ Staged {file}"

def unstage_file(file):
    if file in st.session_state.staging_area:
        st.session_state.staging_area.remove(file)
        st.session_state.command_history.append(f"$ git reset {file}")
        st.session_state.feedback = f"✓ Unstaged {file}"

def make_commit(message):
    if not st.session_state.staging_area:
        st.session_state.feedback = "❌ Nothing to commit! Stage files first."
        return
    if not message.strip():
        st.session_state.feedback = "❌ Commit message required!"
        return
    
    commit = {
        'id': len(st.session_state.commits) + 1,
        'message': message,
        'files': st.session_state.staging_area.copy(),
        'branch': st.session_state.current_branch,
        'type': 'commit'
    }
    st.session_state.commits.insert(0, commit)
    st.session_state.staging_area = []
    st.session_state.command_history.append(f'$ git commit -m "{message}"')
    st.session_state.feedback = f"✓ Committed: {message}"
    st.session_state.score += 10

def create_branch(name):
    if not name.strip():
        st.session_state.feedback = "❌ Branch name required!"
        return
    if name in st.session_state.branches:
        st.session_state.feedback = "❌ Branch already exists!"
        return
    st.session_state.branches.append(name)
    st.session_state.command_history.append(f"$ git branch {name}")
    st.session_state.feedback = f"✓ Created branch: {name}"
    st.session_state.score += 15

def switch_branch(branch):
    st.session_state.current_branch = branch
    st.session_state.command_history.append(f"$ git checkout {branch}")
    st.session_state.feedback = f"✓ Switched to branch: {branch}"

def merge_branch(branch):
    if st.session_state.current_branch == branch:
        st.session_state.feedback = "❌ Cannot merge branch into itself!"
        return
    
    commit = {
        'id': len(st.session_state.commits) + 1,
        'message': f"Merge branch '{branch}' into {st.session_state.current_branch}",
        'files': [],
        'branch': st.session_state.current_branch,
        'type': 'merge'
    }
    st.session_state.commits.insert(0, commit)
    st.session_state.command_history.append(f"$ git merge {branch}")
    st.session_state.feedback = f"✓ Merged {branch} into {st.session_state.current_branch}"
    st.session_state.score += 25

def reset_level():
    st.session_state.commits = []
    st.session_state.branches = ['main']
    st.session_state.current_branch = 'main'
    st.session_state.staging_area = []
    st.session_state.command_history = []
    st.session_state.feedback = ''

# Check if level is complete
if check_level_complete():
    if st.session_state.level < len(levels) - 1:
        st.balloons()
        st.success("🎉 Level Complete! Moving to next level...")
        st.session_state.level += 1
        st.session_state.score += 50
        reset_level()
        st.rerun()
    else:
        st.balloons()
        st.success("🏆 Congratulations! You've mastered Git basics!")

# Header
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
    }
    .score-badge {
        background: rgba(255, 255, 255, 0.2);
        padding: 0.5rem 1rem;
        border-radius: 8px;
        display: inline-block;
    }
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])
with col1:
    st.title("🎮 Git Quest")
    st.markdown("*Learn Git through interactive challenges*")
with col2:
    st.markdown(f"### 🏆 Score: {st.session_state.score}")

# Progress bar
progress = (st.session_state.level + 1) / len(levels)
st.progress(progress)
st.caption(f"Level {st.session_state.level + 1} of {len(levels)}")

# Current level info
current_level = levels[st.session_state.level]
st.markdown(f"## {current_level['title']}")
st.info(current_level['description'])
st.success(f"🎯 **Goal:** {current_level['goal']}")

with st.expander("💡 Need Help? Click for Hints"):
    for hint in current_level['hints']:
        st.write(f"• {hint}")

# Feedback
if st.session_state.feedback:
    if "❌" in st.session_state.feedback:
        st.error(st.session_state.feedback)
    elif "🎉" in st.session_state.feedback or "✓" in st.session_state.feedback:
        st.success(st.session_state.feedback)
    else:
        st.info(st.session_state.feedback)

# Main layout
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📁 Working Directory")
    for file in st.session_state.working_dir:
        cols = st.columns([3, 1])
        with cols[0]:
            st.text(file)
        with cols[1]:
            if file not in st.session_state.staging_area:
                if st.button("Stage", key=f"stage_{file}"):
                    stage_file(file)
                    st.rerun()
            else:
                st.success("Staged")
    
    st.markdown("---")
    st.markdown("### ⭐ Staging Area")
    if not st.session_state.staging_area:
        st.caption("No files staged")
    else:
        for file in st.session_state.staging_area:
            cols = st.columns([3, 1])
            with cols[0]:
                st.text(f"✓ {file}")
            with cols[1]:
                if st.button("Unstage", key=f"unstage_{file}"):
                    unstage_file(file)
                    st.rerun()
    
    st.markdown("---")
    commit_msg = st.text_input("Commit message:", key="commit_input")
    if st.button("💾 Commit", type="primary", use_container_width=True):
        make_commit(commit_msg)
        st.rerun()
    
    st.markdown("---")
    st.markdown("### 🌿 Branches")
    for branch in st.session_state.branches:
        cols = st.columns([2, 1, 1])
        with cols[0]:
            is_current = branch == st.session_state.current_branch
            st.markdown(f"**{branch}** {'← current' if is_current else ''}")
        with cols[1]:
            if not is_current:
                if st.button("Switch", key=f"switch_{branch}"):
                    switch_branch(branch)
                    st.rerun()
        with cols[2]:
            if not is_current:
                if st.button("Merge", key=f"merge_{branch}"):
                    merge_branch(branch)
                    st.rerun()
    
    st.markdown("---")
    cols = st.columns([3, 1])
    with cols[0]:
        new_branch = st.text_input("New branch name:", key="branch_input")
    with cols[1]:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Create", key="create_branch"):
            create_branch(new_branch)
            st.rerun()

with col2:
    st.markdown("### 📜 Commit History")
    if not st.session_state.commits:
        st.caption("No commits yet")
    else:
        for commit in st.session_state.commits[:10]:
            with st.container():
                if commit['type'] == 'merge':
                    st.markdown(f"**🔀 {commit['message']}**")
                else:
                    st.markdown(f"**💾 {commit['message']}**")
                st.caption(f"{commit['branch']} branch")
                if commit['files']:
                    st.caption(f"Files: {', '.join(commit['files'])}")
                st.markdown("---")
    
    st.markdown("### 💻 Terminal")
    terminal_text = "\n".join(st.session_state.command_history[-15:]) if st.session_state.command_history else "Ready for commands..."
    st.code(terminal_text, language="bash")
    
    if st.button("🔄 Reset Level", type="secondary", use_container_width=True):
        reset_level()
        st.rerun()