"""V4 · Routing effects in a mixture of experts"""
import json

import numpy as np


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def v4():
    """Replay both routes against both expert vectors, then add the shared branch."""
    def route(logits, k=2):
        idx = np.argsort(-logits, kind="stable")[:k]
        w = np.zeros_like(logits, dtype=float)
        p = np.exp(logits[idx] - logits[idx].max())
        # TODO route_weights · See README.md for the exercise.
        w[idx] = todo("route_weights")
        return w

    G = np.stack([route(np.log(z)) for z in ([3, 2, 1], [1, 3, 2])])
    E = np.array([[1., 0., -1.], [2., 1., 3.]])
    shared = np.array([.1, .4])
    Y = G @ E.T + shared[0]
    a, b, c, d = Y.ravel()
    return dict(routes=G, replay=Y, router=c-a, expert=b-a, interaction=d-c-b+a,
                shared=shared[1]-shared[0], full=G[1] @ E[1] + shared[1])


if __name__ == "__main__":
    print(json.dumps(v4(), default=lambda x: x.tolist(), indent=2, allow_nan=False))
