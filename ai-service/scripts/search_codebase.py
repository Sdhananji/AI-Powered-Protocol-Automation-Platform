from app.tools.file_tools import FileTools

def main():

    tools = FileTools("sample-data")

    results = tools.search_files(
        "NostroAccountServiceCoreI"
    )

    print ("search results:")

    for result in results: 
        print(result)

if __name__ == "__main__":
    main()