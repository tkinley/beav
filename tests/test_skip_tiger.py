import subprocess
from pathlib import Path

def test_skip_tiger(tmp_path):
    # 1) Create a minimal FASTA file
    fasta = tmp_path / "dummy.fna"
    fasta.write_text(">seq1\nATGC\n")

    # 2) Build the beav command with skip flags
    cmd = [
        "beav",
        "--skip_tiger",
        "--skip_bakta",
        "--skip_integronfinder",
        "--skip_defensefinder",
        "--skip_gapmind",
        "--skip_antismash",
        "--input", str(fasta)
    ]

    # 3) Run the command
    result = subprocess.run(cmd, capture_output=True, text=True)

    # 4) Test that Beav exited cleanly
    assert result.returncode == 0, f"Beav failed: {result.stderr}"

    # 5) Check that TIGER output was NOT created
    output_dir = tmp_path / "dummy"
    tiger_file = output_dir / "tables" / "dummy_TIGER2_final.table.out"
    assert not tiger_file.exists(), "TIGER output was generated despite --skip_tiger"

    # 6) Confirm the log mentions TIGER was skipped
    combined = result.stdout + result.stderr
    assert "TIGER2: skipped" in combined, "Did not see 'TIGER2: skipped' in logs"
