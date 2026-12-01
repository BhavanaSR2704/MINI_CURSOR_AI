
from agent import generate_website
from tools import create_folder, create_file

print("\n===================================")
print("       MINI CURSOR AI")
print("===================================")

while True:

    user_prompt = input("\nEnter your instruction: ")

    if user_prompt.lower() == "exit":
        break

    try:
        print("\nGenerating website code...\n")

        project = generate_website(user_prompt)

        folder_name = project["project_name"]

        print("Creating project folder...")
        print(create_folder(folder_name))

        for file in project["files"]:

            print(f"Creating {file['filename']}...")

            result = create_file(
                folder_name,
                file["filename"],
                file["content"]
            )

            print(result)

        print("\nWebsite generated successfully!")

    except Exception as e:
        print("Error:", e)
