#Parte 1

from collections import deque
import random

class AVLTree:
    def __init__(self):
        self.root = None

class AVLNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.parent = None
        self.leftnode = None
        self.rightnode = None
        self.bf = 0

def insertR(node, root, Tree):
    if(node.key<root.key):
        if root.leftnode == None:
             node.parent= root
             root.leftnode=node
             reBalanceR(node, Tree)
             return
        else:
             return insertR(node, root.leftnode, Tree)
    else:
        if root.rightnode == None:
             node.parent= root
             root.rightnode=node
             reBalanceR(node, Tree)
             return
        else:
             return insertR(node, root.rightnode, Tree)

def insert(key, value, AVLT):
    newNode= AVLNode( key, value)
    if AVLT.root == None:
        AVLT.root= newNode
        return
    else:
        return insertR(newNode, AVLT.root, AVLT)

def rotateLeft(Tree, avlnode):
    if Tree.root is None:
        return None

    newRoot = avlnode.rightnode
    avlnode.rightnode = newRoot.leftnode
    if newRoot.leftnode  is not None:
        newRoot.leftnode.parent = avlnode

    newRoot.parent = avlnode.parent
    if avlnode.parent is None:
        Tree.root = newRoot
    else:
        if avlnode.parent.leftnode == avlnode:
            avlnode.parent.leftnode = newRoot
        else:
            avlnode.parent.rightnode = newRoot

    newRoot.leftnode = avlnode
    avlnode.parent = newRoot
    return Tree.root


def rotateRight(Tree, avlnode):
    if Tree.root is None:
        return None

    newRoot = avlnode.leftnode
    avlnode.leftnode = newRoot.rightnode
    if newRoot.rightnode is not None:
        newRoot.rightnode.parent = avlnode

    newRoot.parent = avlnode.parent
    if avlnode.parent is None:
        Tree.root = newRoot
    else:
        if avlnode.parent.rightnode == avlnode:
            avlnode.parent.rightnode = newRoot
        else:
            avlnode.parent.leftnode = newRoot

    newRoot.rightnode = avlnode
    avlnode.parent = newRoot
    return Tree.root


def calculateBalance(AVLTree):
    return calculateBalanceR(AVLTree.root)

def calculateBalanceR(node):
     if node== None:
        return 0
     hleft= height(node.leftnode)
     hright= height(node.rightnode)
     bf= hleft- hright
     node.bf= bf
     return hleft, hright

def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.leftnode), height(node.rightnode))

def reBalance(AVLTree):
    if AVLTree.root ==None:
        return
    reBalanceW(AVLTree.root, AVLTree)
    return 

def reBalanceW(node, Tree):
    if node != None:
        reBalanceW(node.leftnode, Tree)
        reBalanceW(node.rightnode, Tree)
        if abs(node.bf)>1: 
            reBalanceR(node, Tree)
        return

def reBalanceR(node, Tree):
    current = node
    while current is not None:
        current.bf = height(current.leftnode) - height(current.rightnode)

        if current.bf > 1:
            if current.leftnode and current.leftnode.bf >= 0:
                rotateRight(Tree, current)
            else: 
                rotateLeft(Tree, current.leftnode)
                rotateRight(Tree, current)

        elif current.bf < -1:
            if current.rightnode and current.rightnode.bf <= 0:
                rotateLeft(Tree, current)
            else:
                rotateRight(Tree, current.rightnode)
                rotateLeft(Tree, current)

        current = current.parent

def delete(key, Tree):
    if Tree.root==None:
        return None
    else:
          return deleteR(key, Tree.root, Tree)

def deleteR(key, root, Tree):
     if current is None:
        return
     current= root
     if current.key == key:
          parent= current.parent 
          if current.leftnode is None and current.rightnode is None:
                    
                    case1(current, Tree)
          elif current.leftnode is None or current.leftnode is None:
                    case2(current, Tree)
          else: 
                    case3(current)
          reBalanceR(parent, Tree)
     if current.key< key:
          if current.leftnode == None:
               return
          else:
              deleteR(key, current.leftnode)
     else:
        if current.rightnode == None:
            return
        else:
            deleteR(key, current.rightnode)
    
     return
    
def case1(current, Tree):
     if current.parent==None:
         Tree.root=None
     if current.parent.rightnode== current:
         current.parent.rightnode=None
     else:
         current.parent.leftnode=None
     current.parent=None
     return

def case2(current, Tree):
    if current.leftnode is not None:
        child= current.leftnode
    else:
        child= current.rightnode
    if current.parent is None:
        Tree.root= child
        return
    child.parent = current.parent
    if current.parent.rightnode == current:
        current.parent.rightnode = child
    else:
        current.parent.leftnode = child
    current.parent = None

def case3(current):
    successor = current.rightnode
    while successor.leftnode is not None:
        successor = successor.leftnode
    current.key = successor.key
    current.value = successor.value
    if successor.rightnode is None:
        case1(successor)
    else:
        case2(successor)

     
avl = AVLTree()
insert(10, "A", avl)
insert(5, "B", avl)
insert(15, "C", avl)
insert(3, "D", avl)
insert(7, "E", avl)

# Función para imprimir el árbol de forma visual
def print_tree(root):
    if root is None:
        print("Árbol vacío")
        return
    
    queue = deque([(root, 0)])  # (nodo, nivel)
    
    while queue:
        node, level = queue.popleft()
        
        # Determinar el padre
        padre = node.parent.key if node.parent else None
        
        # Determinar hijos
        hijos = []
        if node.leftnode:
            hijos.append(f"Izq: {node.leftnode.key}")
            queue.append((node.leftnode, level + 1))
        else:
            hijos.append("Izq: None")
        
        if node.rightnode:
            hijos.append(f"Der: {node.rightnode.key}")
            queue.append((node.rightnode, level + 1))
        else:
            hijos.append("Der: None")
        
        print(f"Nivel {level} | Nodo: {node.key} | Padre: {padre} | Hijos -> {', '.join(hijos)}")

A = AVLTree()
insert(1, "A", A)
insert(2, "B", A)
insert(6, "C", A)
insert(3, "D", A)
insert(5, "E", A)
insert(4, "F", A)

B = AVLTree()
insert(9, "G", B)
insert(11, "H", B)
insert(32, "I", B)
insert(10, "J", B)
insert(8, "K", B)
insert(112, "L", B)

print("A:")
print_tree(A.root)
print("B:")
print_tree(B.root)




#Parte 2

def everyKey(A, B):
    X= AVLTree()
    bigger= A.root.key
    smaller= B.root.key
    return everyKeyR(A.root, bigger, B.root, smaller, X)

def everyKeyR(nodeA, bigger, nodeB, smaller, X):
    if nodeA != None:
        everyKeyR(nodeA.leftnode,bigger, nodeB, smaller, X)
        everyKeyR(nodeA.rightnode,bigger, nodeB, smaller, X)
        insert(nodeA.key, nodeA.value, X)
        if nodeA.key>bigger:
            bigger=nodeA.key
    if nodeB != None:
        everyKeyR(nodeA, bigger, nodeB.leftnode, smaller, X)
        everyKeyR(nodeA, bigger, nodeB.rightnode, smaller, X)
        insert(nodeB.key, nodeB.value, X)
        if nodeB.key<smaller:
            smaller=nodeB.key
    if nodeA ==None and nodeB == None:
        insert(random.randint(bigger, smaller), "X", X)
        print_tree(X.root)
        return
    else:
        return

everyKey(A, B)