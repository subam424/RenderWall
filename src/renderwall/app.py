import os
import signal
import objc
from Foundation import NSObject
from AppKit import (
    NSApplication,
    NSApp,
    NSApplicationActivationPolicyAccessory,
    NSStatusBar,
    NSSquareStatusItemLength,
    NSImage,
    NSMenu,
    NSMenuItem,
)

class AppDelegate(NSObject):
    def init(self):
        self = objc.super(AppDelegate, self).init()
        if self is None:
            return None
        self.status_item = None
        return self

    def applicationDidFinishLaunching_(self, notification):
        print("1. App finished launching", flush=True)
        NSApp.setActivationPolicy_(NSApplicationActivationPolicyAccessory)
        self.setup_menu_bar()
        print("2. Menu bar setup complete", flush=True)

    @objc.python_method
    def setup_menu_bar(self):
        self.status_item = NSStatusBar.systemStatusBar().statusItemWithLength_(
            NSSquareStatusItemLength
        )

        button = self.status_item.button()
        print("3. Status bar button:", button, flush=True)
        if button:
            image = NSImage.imageWithSystemSymbolName_accessibilityDescription_(
                "play.desktopcomputer", "RenderWall"
            )
            button.setImage_(image)

        menu = NSMenu.alloc().init()

        test_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "Test Click", "onTestClick:", "t"
        )
        test_item.setTarget_(self)
        menu.addItem_(test_item)
        menu.addItem_(NSMenuItem.separatorItem())

        quit_item = NSMenuItem.alloc().initWithTitle_action_keyEquivalent_(
            "Quit", "terminate:", "q"
        )
        menu.addItem_(quit_item)

        self.status_item.setMenu_(menu)

    def onTestClick_(self, sender):
        print("RenderWall menu item clicked!")


def run():
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    app = NSApplication.sharedApplication()
    delegate = AppDelegate.alloc().init()
    app.setDelegate_(delegate)
    app.run()