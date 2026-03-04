import pandas as pd

if __name__ == '__main__':

    # Filter this text

    df_text_and_number = pd.DataFrame({
        "text": ["apple123", "banana", "cherry456", "dragonfruit", "elderberry789"]
    })

    # print out text NOT containing digits
    with_digits = df_text_and_number[
        ~df_text_and_number["text"].str.contains(r"\d", regex=True) # ~ == NOT
    ]

    df_text_and_number["filtered"] = df_text_and_number["text"].str.replace(r"\d", "", regex=True)
    df_text_and_number["digits"] = df_text_and_number["text"].str.extract(r"(\d+)")

    print(with_digits)
    print(df_text_and_number)

    df_strings_whitespaces = pd.DataFrame({
        "text": [
            "hello world       ",
            "      hello\tworld",
            "hello   world.    ",
            "hello\nworld.     ",
            "helloworld.       "
        ]
    })

    df_strings_whitespaces["text"] = (df_strings_whitespaces["text"]
                                      .str.replace(r"\s+", " ", regex=True)
                                      .str.strip()
                                      )

    print(df_strings_whitespaces.values)

    df_utf_problem = pd.DataFrame({
        "text": [
            "café",
            "naïve",
            "Malmö",
            "Göteborg",
            "Stockholm",
            "a123"
        ]
    })

    result = df_utf_problem[df_utf_problem["text"].str.contains(r"\w", case=False, regex=True)]

    result2 = df_utf_problem[df_utf_problem["text"].str.strip().str.isalpha()]

    print(result)
    print(result2)

    df_az_only = pd.DataFrame({
        "text": [
            "Stockholm",
            "Malmö",
            "Göteborg",
            "Åsa",
            "Äke",
            "Björn",
            "José",
            "Zoë",
            "Søren",
            "François"
        ]
    })

    print(df_az_only)

    var_az = df_az_only[df_az_only["text"].str.contains(r"^[a-z, A-Z]+$", case=False, regex=True)]

    print(var_az)

    