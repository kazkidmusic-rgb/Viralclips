# S-603: fitting emotions

- `examples/all-five.jpg`: fear, sadness, relief, curiosity and joy, each as a whole figure and as a face. The five are also separate pictures.
- `scenes.md`: what changes in S-595, S-596 and S-593.
- The rule is section 8 of the [style guide](../style/README.md).
- `source/emo.py` has the five poses and `source/man.py` the face. A face takes `fear`, `sad`, `relief`, `curious` and `joy` from 0 to 1, on key times, so an emotion can grow or fade.

T1 only: no video has been changed for this story yet. The test of S-595 already uses fear and joy.
