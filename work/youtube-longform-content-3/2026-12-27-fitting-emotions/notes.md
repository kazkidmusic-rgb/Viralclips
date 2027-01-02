# S-603: fitting emotions

- `examples/all-five.jpg`: fear, sadness, relief, curiosity and joy, each as a whole figure and as a face. The five are also separate pictures.
- `scenes.md`: what changes in S-595, S-596 and S-593.
- The rule is section 8 of the [style guide](../style/README.md).
- `source/emo.py` has the five poses and `source/man.py` the face. A face takes `fear`, `sad`, `relief`, `curious` and `joy` from 0 to 1, on key times, so an emotion can grow or fade.

After review by Lui: curiosity now has a neutral mouth, a tilted head and a hand at the chin, and joy no longer hides the mouth behind an arm. `examples/small-other-builds.jpg` shows the five small, without names or colors, on three other characters.
