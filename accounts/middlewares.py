import time


def request_logging_middleware(get_response):

    def middleware(request):

        # 1. Request processing start time
        start_time = time.perf_counter()

        # 2. Request details
        print(f"REQUEST: {request.method} {request.path}")

        # 3. Send request to next handler
        response = get_response(request) 

        # 4. Calculate processing time
        end_time = time.perf_counter()
        duration = (end_time - start_time) * 1000

        # 5. Print response details
        print(
            f"RESPONSE: {response.status_code} "
            f"| Time: {duration:.2f} ms"
        )

        # 6. Return response
        return response

    return middleware