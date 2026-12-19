from AppKit import (
    NSWindow,
    NSScreen,
    NSColor,
    NSBorderlessWindowMask,
    NSBackingStoreBuffered,
    NSWindowCollectionBehaviorCanJoinAllSpaces,
    NSWindowCollectionBehaviorStationary,
    NSWindowCollectionBehaviorIgnoresCycle,
)
from Quartz import CGWindowLevelForKey, kCGDesktopWindowLevelKey

class DesktopWindowController:
    def __init__(self):
        self.window = None

    def setup(self):
        screen = NSScreen.mainScreen()
        if not screen:
            return

        self.window = NSWindow.alloc().initWithContentRect_styleMask_backing_defer_(
            screen.frame(),
            NSBorderlessWindowMask,
            NSBackingStoreBuffered,
            False
        )

        desktop_level = CGWindowLevelForKey(kCGDesktopWindowLevelKey)
        self.window.setLevel_(desktop_level+1)

        self.window.setCollectionBehavior_(
            NSWindowCollectionBehaviorCanJoinAllSpaces
            | NSWindowCollectionBehaviorStationary
            | NSWindowCollectionBehaviorIgnoresCycle
        )

        self.window.setIgnoresMouseEVents_(True)
        self.window.setHasShadow_(False)

        self.window.setOpaque_(True)
        self.window.setBackgroundColor_(NSColor.systemIndigoColor())

        self.window.orderFrontRegardless()


    def update_frame(self):
        if self.window and NSScreen.mainScreen():
            self.window.setFrame_display_(NSScreen.mainScreen().frame, True)

        