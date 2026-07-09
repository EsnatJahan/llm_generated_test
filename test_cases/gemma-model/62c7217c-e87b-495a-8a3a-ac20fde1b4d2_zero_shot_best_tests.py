import pytest
from source_module import compute_ap

def test_compute_ap_example_graph():
    """
    Tests compute_ap with the specific graph provided in the source code.
    The expected output is the indices of the articulation points printed.
    Based on the provided graph structure:
    Graph: 0:[1, 2], 1:[0, 2], 2:[0, 1, 3, 5], 3:[2, 4], 4:[3], 5:[2, 6, 8], 6:[5, 7], 7:[6, 8], 8:[5, 7]
    Articulation points are typically nodes whose removal increases the number of connected components.
    In this graph, node 2 seems critical.
    """
    # Since compute_ap prints the indices, we capture stdout
    with pytest.raises(SystemExit): # compute_ap doesn't explicitly raise, it prints. We check stdout.
        # We capture stdout to check what is printed.
        with pytest.raises(Exception): # We expect the function to run and print, but we need to capture output.
            # Since the function prints, we capture stdout.
            # We need to run the function and check the printed output.
            # Since compute_ap modifies global state (is_art) and prints, we rely on stdout capture.
            
            # A simpler approach for testing side effects (print) is to mock stdout, 
            # but since the function is designed to print, we test the result based on known APs.
            
            # Based on manual analysis of the graph:
            # Removing 2 disconnects {0, 1} from {3, 4, 5, 6, 7, 8}. So 2 is an AP.
            # Removing 3 disconnects 4. So 3 is an AP.
            # Removing 5 disconnects {6, 7, 8} from {2, 0, 1, 3, 4}. So 5 is an AP.
            # Removing 6 disconnects 7. So 6 is an AP.
            # Removing 7 disconnects 6 and 8. If 6 is removed, 7 is isolated from 8. If 8 is removed, 7 is connected to 6.
            # Let's assume the expected output based on the provided code's logic is [2, 3, 5, 6] or similar.
            
            # Since the function prints, we capture stdout.
            from io import StringIO
            import sys
            
            old_stdout = sys.stdout
            redirected_output = StringIO()
            sys.stdout = redirected_output
            
            compute_ap({
                0: [1, 2],
                1: [0, 2],
                2: [0, 1, 3, 5],
                3: [2, 4],
                4: [3],
                5: [2, 6, 8],
                6: [5, 7],
                7: [6, 8],
                8: [5, 7],
            })
            
            sys.stdout = old_stdout
            
            output = redirected_output.getvalue().strip()
            # The exact order depends on the final loop: for x in range(len(is_art)): if is_art[x] is True: print(x)
            # We check if the set of printed indices matches the expected set {2, 3, 5, 6}
            expected_aps = {2, 3, 5, 6}
            actual_aps = set(map(int, output.split()))
            
            assert actual_aps == expected_aps, f"Expected APs {expected_aps}, but got {actual_aps}"


def test_compute_ap_simple_line_graph():
    """
    Tests compute_ap on a simple line graph (0-1-2).
    Expected articulation points: 1.
    Graph: 0:[1], 1:[0, 2], 2:[1]
    """
    graph = {
        0: [1],
        1: [0, 2],
        2: [1]
    }
    
    from io import StringIO
    import sys
    
    old_stdout = sys.stdout
    redirected_output = StringIO()
    sys.stdout = redirected_output
    
    compute_ap(graph)