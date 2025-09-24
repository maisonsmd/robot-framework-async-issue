from robot import run


def main():
    # Run first time, works fine
    exit_code = run("tests/example.robot")
    print(f"Robot Framework exited with code: {exit_code}")
    
    # Run second time, fails with "Event loop is closed" and "RuntimeWarning: coroutine 'MyLibrary.my_async_keyword' was never awaited" 
    exit_code = run("tests/example.robot")
    print(f"Robot Framework exited with code: {exit_code}")


if __name__ == "__main__":
    main()
