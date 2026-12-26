/* Checks thirdparty/patches/cui-cocoa-close.patch by hand, on macOS. Stock CUI 1.6.0
   crashes: a window closed under the pointer still gets a mouseExited:. Opens 12
   windows; keep the pointer still. With libcui.a from a CUI build:

   clang -I thirdparty/cui/include docs/dev/issues/cui-cocoa-close.c libcui.a \
     -framework Cocoa -framework OpenGL -framework ApplicationServices \
     -framework QuartzCore -framework CoreText -framework Metal \
     -framework UniformTypeIdentifiers -o /tmp/close && MallocScribble=1 /tmp/close */
#include <ApplicationServices/ApplicationServices.h>
#include <cui/cui.h>
#include <cui/cui_app.h>
#include <stdio.h>
static void spin(cui_app *a, int n) { while (n-- && cui_app_frame(a)) cui_request_wakeup(cui_app_ui(a), 0.01f); }
int main(void) {
    CGEventRef e = CGEventCreate(NULL); CGPoint p = CGEventGetLocation(e); CFRelease(e);
    for (int i = 0; i < 6; i++) {
        cui_app_desc d = {.title = "a", .width = 400, .height = 300};
        cui_app *a = cui_app_create(&d);
        cui_app_set_position(a, (int)p.x - 200, (int)p.y - 150);
        spin(a, 40);
        cui_app_destroy(a);
        a = cui_app_create(&d);
        cui_app_set_position(a, p.x > 700 ? 20 : 900, 60);
        spin(a, 25);
        cui_app_destroy(a);
        printf("round %d ok\n", i); fflush(stdout);
    }
}
