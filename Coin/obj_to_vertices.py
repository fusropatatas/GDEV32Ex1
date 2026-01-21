# obj_to_vertices.py
# OBJ -> OpenGL vertex array
#
# Output format:
# x, y, z,  r, g, b,  s, t

import sys

if len(sys.argv) != 2:
    print("Usage: python obj_to_vertices.py model.obj")
    sys.exit(1)

obj_file = sys.argv[1]

positions = []
texcoords = []
vertices = []

# constant color (white)
R, G, B = 1.0, 1.0, 1.0

with open(obj_file, "r") as f:
    for line in f:
        # vertex position
        if line.startswith("v "):
            _, x, y, z = line.split()
            positions.append((float(x), float(y), float(z)))

        # texture coordinate
        elif line.startswith("vt "):
            _, u, v = line.split()
            # flip v for OpenGL
            texcoords.append((float(u), 1.0 - float(v)))

        # face
        elif line.startswith("f "):
            parts = line.split()[1:]

            # triangulate face (fan method)
            for i in range(1, len(parts) - 1):
                tri = [parts[0], parts[i], parts[i + 1]]

                for vert in tri:
                    vals = vert.split("/")

                    pos_index = int(vals[0]) - 1
                    tex_index = int(vals[1]) - 1 if len(vals) > 1 and vals[1] else None

                    x, y, z = positions[pos_index]

                    if tex_index is not None:
                        s, t = texcoords[tex_index]
                    else:
                        s, t = 0.0, 0.0

                    vertices.append((
                        x, y, z,
                        R, G, B,
                        s, t
                    ))


with open("chest.txt", "w") as obj:
    # obj.write(str(len(vertices)) + "\n")
    for v in vertices:
        obj.write(
            "{:.6f} {:.6f} {:.6f}  "
            "{:.2f} {:.2f} {:.2f}  "
            "{:.6f} {:.6f}\n".format(*v)
        )

# Output C++ array
print("// Generated from", obj_file)
print("float modelVertices[] = {")

for v in vertices:
    print(
        "    {:.6f}f, {:.6f}f, {:.6f}f,  "
        "{:.2f}f, {:.2f}f, {:.2f}f,  "
        "{:.6f}f, {:.6f}f,".format(*v)
    )

print("};")
print("\nconst int MODEL_VERTEX_COUNT =", len(vertices), ";")
print("const int MODEL_STRIDE = 8;")
