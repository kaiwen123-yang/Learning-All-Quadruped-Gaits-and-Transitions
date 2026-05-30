# User Confirmation Before Install

Before any P3.1 installation/import/headless work, the user must answer:

- I allow creating conda environment `allgaits-igym-py38`: yes/no
- I have downloaded Isaac Gym Preview 4: yes/no
- Isaac Gym package path:
- Allow extracting to `$WORKSPACE_ROOT/external/isaacgym`: yes/no
- Allow installing Python dependencies inside `allgaits-igym-py38`: yes/no
- Allow running `import isaacgym` validation: yes/no
- Allow running one headless Isaac Gym sample: yes/no
- Allow adjusting `.wslconfig` memory if needed: yes/no
- If strict Isaac Gym fails, allow switching to Isaac Lab engineering port: yes/no

Until these are answered, scripts in this repository remain dry-run planning scripts only.
