package tw.jjptt.driverlingo;

import android.os.Bundle;
import androidx.activity.EdgeToEdge;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
        // 手機字體放大時不要讓 App 版面撐爆；App 自己用 dvh 縮放字
        getBridge().getWebView().getSettings().setTextZoom(100);
    }
}
