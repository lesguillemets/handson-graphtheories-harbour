import marimo

__generated_with = "0.23.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import networkx as nx
    import matplotlib.pyplot as plt
    import marimo as mo

    return nx, plt


@app.cell
def _(nx):
    G = nx.Graph()
    G.add_nodes_from([1,3])
    G.add_edges_from([ (1,2), (1,3), (2,3)])
    return (G,)


@app.cell
def _(G):
    assert(isinstance(G.nodes[1], dict))
    print(type(G.nodes))
    print(G.nodes[1])

    return


@app.cell
def _(G, nx, plt):
    G.nodes[1]['initial'] = 'M'
    G.nodes[2]['initial'] = 'A'
    G.nodes[3]['initial'] = 'G'
    g_labels=nx.get_node_attributes(G, 'initial')
    assert(isinstance(g_labels, dict))
    print(g_labels)
    nx.draw(G, labels=g_labels, font_weight='bold')
    plt.gca()
    return


if __name__ == "__main__":
    app.run()
