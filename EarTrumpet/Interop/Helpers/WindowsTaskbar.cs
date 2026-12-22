using System;
using System.Diagnostics;
using System.Runtime.InteropServices;
using System.Windows.Forms;

namespace EarTrumpet.Interop.Helpers
{
    public sealed class WindowsTaskbar
    {
        public struct State
        {
            public Position Location;
            public RECT Size;
            public Screen ContainingScreen;
            public bool IsAutoHideEnabled;

            public bool IsHorizontal
            {
                get { return Location == Position.Bottom || Location == Position.Top; }
            }
        }

        // Must match AppBarEdge enum
        public enum Position
        {
            Left = 0,
            Top = 1,
            Right = 2,
            Bottom = 3
        }

        public static uint Dpi => User32.GetDpiForWindow(GetHwnd());

        public static State Current
        {
            get
            {
                var hWnd = GetHwnd();
                var state = new State
                {
                    ContainingScreen = Screen.FromHandle(hWnd),
                    // Position.Left is 0, so an undetected edge used to pin the
                    // flyout to the left edge of the screen. Default to the
                    // common bottom taskbar until detection proves otherwise.
                    Location = Position.Bottom,
                };
                var appBarData = new APPBARDATA
                {
                    cbSize = (uint)Marshal.SizeOf(typeof(APPBARDATA)),
                    hWnd = hWnd
                };

                // SHAppBarMessage: Understands Taskbar auto-hide
                // state (the window is positioned across screens).
                if (Shell32.SHAppBarMessage(AppBarMessage.GetTaskbarPos, ref appBarData) != UIntPtr.Zero)
                {
                    state.Size = appBarData.rect;
                    state.Location = (Position)appBarData.uEdge;
                }
                else
                {
                    User32.GetWindowRect(hWnd, out state.Size);

                    if (state.ContainingScreen != null)
                    {
                        var screen = state.ContainingScreen;
                        bool detected = false;
                        if (state.Size.Bottom == screen.Bounds.Bottom && state.Size.Top == screen.Bounds.Top)
                        {
                            state.Location = (state.Size.Left == screen.Bounds.Left) ? Position.Left : Position.Right;
                            detected = true;
                        }
                        if (state.Size.Right == screen.Bounds.Right && state.Size.Left == screen.Bounds.Left)
                        {
                            state.Location = (state.Size.Top == screen.Bounds.Top) ? Position.Top : Position.Bottom;
                            detected = true;
                        }
                        if (!detected)
                        {
                            // Taskbar does not span the full screen edge
                            // (custom dock/top bar, hidden taskbar): derive
                            // the edge from the rect shape and center.
                            int width = state.Size.Right - state.Size.Left;
                            int height = state.Size.Bottom - state.Size.Top;
                            if (width > 0 && height > 0)
                            {
                                if (width >= height)
                                {
                                    int centerY = state.Size.Top + (height / 2);
                                    state.Location = centerY < screen.Bounds.Top + (screen.Bounds.Height / 2) ? Position.Top : Position.Bottom;
                                }
                                else
                                {
                                    int centerX = state.Size.Left + (width / 2);
                                    state.Location = centerX < screen.Bounds.Left + (screen.Bounds.Width / 2) ? Position.Left : Position.Right;
                                }
                            }
                        }
                    }
                }

                // With a custom dock/top bar replacing or hiding the real
                // taskbar, detection above can report an edge that does not
                // match the taskbar rect at all (e.g. Left for a wide,
                // horizontal bar), which pins the flyout to the left edge.
                // Sanity-check the edge against the rect shape and re-derive
                // it from the rect center when they disagree.
                if (state.ContainingScreen != null)
                {
                    var bounds = state.ContainingScreen.Bounds;
                    int width = state.Size.Right - state.Size.Left;
                    int height = state.Size.Bottom - state.Size.Top;
                    if (width > 0 && height > 0)
                    {
                        bool rectIsHorizontal = width >= height;
                        bool edgeIsHorizontal = state.Location == Position.Top || state.Location == Position.Bottom;
                        if (rectIsHorizontal && !edgeIsHorizontal)
                        {
                            int centerY = state.Size.Top + (height / 2);
                            state.Location = centerY < bounds.Top + (bounds.Height / 2) ? Position.Top : Position.Bottom;
                        }
                        else if (!rectIsHorizontal && edgeIsHorizontal)
                        {
                            int centerX = state.Size.Left + (width / 2);
                            state.Location = centerX < bounds.Left + (bounds.Width / 2) ? Position.Left : Position.Right;
                        }
                    }
                }

                var appBarState = (Shell32.AppBarState)Shell32.SHAppBarMessage(AppBarMessage.GetState, ref appBarData);
                state.IsAutoHideEnabled = appBarState.HasFlag(Shell32.AppBarState.ABS_AUTOHIDE);

                Trace.WriteLine($"WindowsTaskbar Current: Location={state.Location}, AutoHide={state.IsAutoHideEnabled}, Taskbar={hWnd}, Size={state.Size}, Monitor={state.ContainingScreen}");
                return state;
            }
        }

        public static IntPtr GetHwnd() => User32.FindWindow("Shell_TrayWnd", null);

        public static IntPtr GetTrayToolbarWindowHwnd()
        {
            IntPtr hWnd = GetHwnd();
            if (hWnd != IntPtr.Zero)
            {
                hWnd = User32.FindWindowEx(hWnd, IntPtr.Zero, "TrayNotifyWnd", IntPtr.Zero);
                if (hWnd != IntPtr.Zero)
                {
                    hWnd = User32.FindWindowEx(hWnd, IntPtr.Zero, "SysPager", IntPtr.Zero);
                    if (hWnd != IntPtr.Zero)
                    {
                        hWnd = User32.FindWindowEx(hWnd, IntPtr.Zero, "ToolbarWindow32", IntPtr.Zero);
                    }
                }
            }
            return hWnd;
        }
    }
}