import os

# --- NASTAVENIE ---
MODEL_FOLDER_NAME = "brno_city"
# ------------------

def generate_sdf():
    # Definujeme MATNU SIVU farbu (ziadny lesk, tmavsia)
    gray_material = """
          <material>
            <ambient>0.4 0.4 0.4 1</ambient>
            <diffuse>0.4 0.4 0.4 1</diffuse>
            <specular>0.1 0.1 0.1 1</specular> </material>
    """

    sdf_content = f"""<?xml version="1.0" ?>
<sdf version="1.6">
  <model name="{MODEL_FOLDER_NAME}">
    <static>true</static>
    <pose>0 0 0 0 0 0</pose>
    <link name="link">
"""

    current_dir = os.getcwd()
    counter = 0

    print("--- GENERUJEM SIVY MODEL ---")

    for root, dirs, files in os.walk(current_dir):
        for file in files:
            if file.endswith(".obj"):
                rel_path = os.path.relpath(os.path.join(root, file), current_dir)
                part_name = f"part_{counter}"
                
                sdf_content += f"""
      <visual name="{part_name}">
        <geometry>
          <mesh>
            <uri>model://{MODEL_FOLDER_NAME}/{rel_path}</uri>
            <scale>1 1 1</scale>
          </mesh>
        </geometry>
        {gray_material}
      </visual>
"""
                counter += 1

    # Pridame tmavu podlahu
    sdf_content += """
      <collision name="ground_collision">
        <geometry>
          <plane>
            <normal>0 0 1</normal>
            <size>10000 10000</size>
          </plane>
        </geometry>
      </collision>
      
      <visual name="ground_visual">
        <geometry>
          <plane>
            <normal>0 0 1</normal>
            <size>10000 10000</size>
          </plane>
        </geometry>
        <material>
            <ambient>0.2 0.2 0.2 1</ambient>
            <diffuse>0.2 0.2 0.2 1</diffuse>
        </material>
      </visual>
    </link>
  </model>
</sdf>
"""

    with open("model.sdf", "w") as f:
        f.write(sdf_content)
    
    print(f"Hotovo! Vygenerovany SIVY model.sdf. Pocet casti: {counter}")

if __name__ == "__main__":
    generate_sdf()
